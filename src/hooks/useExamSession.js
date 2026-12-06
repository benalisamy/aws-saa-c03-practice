import { useState, useEffect, useCallback, useRef } from 'react';
import {
  saveExamAttempt,
  saveActiveSession,
  saveActiveSessionDebounced,
  flushActiveSessionSave,
  getActiveSession,
  clearActiveSession,
  rehydrateAttempt
} from '../utils/storage';
import { calculateQuizResults } from '../utils/scoring';
import { prepareQuizQuestions } from '../utils/randomizer';

export function useExamSession({
  allExamQuestions,
  isBankLoading = false,
  randomSettings,
  onSessionCompleted
}) {
  const [activeSession, setActiveSession] = useState(null);
  const [lastResult, setLastResult] = useState(null);
  const [reviewFilter, setReviewFilter] = useState('all');

  const activeSessionRef = useRef(null);
  const hasHydratedRef = useRef(false);
  const isSubmittingRef = useRef(false);

  const syncActiveSession = useCallback((nextSession) => {
    activeSessionRef.current = nextSession;
    setActiveSession(nextSession);
  }, []);

  // Initialize active session ONLY once the master bank has finished loading
  useEffect(() => {
    if (isBankLoading || !Array.isArray(allExamQuestions) || allExamQuestions.length === 0) {
      return;
    }
    if (hasHydratedRef.current) {
      return;
    }
    hasHydratedRef.current = true;
    const saved = getActiveSession(allExamQuestions, { isBankLoading });
    if (saved) {
      syncActiveSession(saved);
    }
  }, [allExamQuestions, isBankLoading, syncActiveSession]);

  // Flush any pending debounced session writes (including latest timeSpentSeconds) before refresh / tab hide
  const flushSession = useCallback(() => {
    if (activeSessionRef.current) {
      saveActiveSession(activeSessionRef.current);
    } else {
      flushActiveSessionSave();
    }
  }, []);

  useEffect(() => {
    const handleFlush = () => {
      flushSession();
    };
    const handleVisibility = () => {
      if (document.visibilityState === 'hidden') {
        flushSession();
      }
    };
    window.addEventListener('beforeunload', handleFlush);
    window.addEventListener('pagehide', handleFlush);
    document.addEventListener('visibilitychange', handleVisibility);
    return () => {
      window.removeEventListener('beforeunload', handleFlush);
      window.removeEventListener('pagehide', handleFlush);
      document.removeEventListener('visibilitychange', handleVisibility);
    };
  }, [flushSession]);

  // Start new quiz with full question & option randomization
  const startQuiz = useCallback(({
    mode = 'timed',
    questions = allExamQuestions,
    timeLimitMinutes = 130,
    examTitle = 'Practice Exam',
    examSet = null,
    isFinalTest = false
  }) => {
    if (!Array.isArray(questions) || questions.length === 0) {
      return null;
    }

    const preparedQuestions = prepareQuizQuestions(questions, {
      shuffleQuestions: randomSettings?.shuffleQuestions !== false,
      shuffleOptions: randomSettings?.shuffleOptions !== false
    });

    if (preparedQuestions.length === 0) {
      return null;
    }

    const sets = new Set(questions.map(q => q.examSet).filter(Boolean));
    const detectedSet = isFinalTest
      ? null
      : (examSet || (sets.size === 1 && questions.length === 65 ? questions[0].examSet : null));
    const finalFlag = isFinalTest || (!detectedSet && questions.length === 65 && sets.size > 1);

    const deadlineAt = (mode === 'timed' && timeLimitMinutes)
      ? Date.now() + timeLimitMinutes * 60 * 1000
      : null;

    const newSession = {
      id: 'session_' + Date.now(),
      mode,
      questions: preparedQuestions,
      examSet: detectedSet,
      isFinalTest: finalFlag,
      isRandomized: Boolean(
        randomSettings?.shuffleQuestions !== false || randomSettings?.shuffleOptions !== false
      ),
      timeLimitMinutes,
      examTitle,
      startTime: Date.now(),
      deadlineAt,
      timeSpentSeconds: 0,
      currentIndex: 0,
      userAnswers: {},
      flaggedQuestions: {}
    };

    isSubmittingRef.current = false;
    hasHydratedRef.current = true;
    syncActiveSession(newSession);
    saveActiveSession(newSession);
    return newSession;
  }, [allExamQuestions, randomSettings, syncActiveSession]);

  // Update answers during quiz (ultra-light debounced storage)
  const updateAnswers = useCallback((questionId, selectedOptions, currentIndex) => {
    setActiveSession(prev => {
      if (!prev) return null;
      const latestElapsed = activeSessionRef.current?.timeSpentSeconds ?? prev.timeSpentSeconds ?? 0;
      const updated = {
        ...prev,
        timeSpentSeconds: latestElapsed,
        currentIndex,
        userAnswers: {
          ...prev.userAnswers,
          [questionId]: selectedOptions
        }
      };
      activeSessionRef.current = updated;
      saveActiveSessionDebounced(updated);
      return updated;
    });
  }, []);

  // Persist current question navigation index across refreshes without altering answers
  const updateCurrentIndex = useCallback((currentIndex) => {
    setActiveSession(prev => {
      if (!prev || prev.currentIndex === currentIndex) return prev;
      const latestElapsed = activeSessionRef.current?.timeSpentSeconds ?? prev.timeSpentSeconds ?? 0;
      const updated = {
        ...prev,
        timeSpentSeconds: latestElapsed,
        currentIndex
      };
      activeSessionRef.current = updated;
      saveActiveSessionDebounced(updated);
      return updated;
    });
  }, []);

  // Track active elapsed seconds monotonically without re-rendering the entire tree every second
  const updateTimeSpent = useCallback((seconds) => {
    const current = activeSessionRef.current;
    if (!current) return;
    const nextSeconds = Math.max(Number(current.timeSpentSeconds) || 0, Math.max(0, Math.round(Number(seconds) || 0)));
    if (nextSeconds === current.timeSpentSeconds) return;
    const updated = {
      ...current,
      timeSpentSeconds: nextSeconds
    };
    activeSessionRef.current = updated;
    saveActiveSessionDebounced(updated, 5000);
  }, []);

  // Toggle flag
  const toggleFlag = useCallback((questionId) => {
    setActiveSession(prev => {
      if (!prev) return null;
      const latestElapsed = activeSessionRef.current?.timeSpentSeconds ?? prev.timeSpentSeconds ?? 0;
      const currentFlag = !!prev.flaggedQuestions[questionId];
      const updated = {
        ...prev,
        timeSpentSeconds: latestElapsed,
        flaggedQuestions: {
          ...prev.flaggedQuestions,
          [questionId]: !currentFlag
        }
      };
      activeSessionRef.current = updated;
      saveActiveSession(updated);
      return updated;
    });
  }, []);

  // Submit quiz (idempotent against simultaneous timer + click triggers)
  const submitQuiz = useCallback(() => {
    const current = activeSessionRef.current;
    if (!current || isSubmittingRef.current) return null;
    isSubmittingRef.current = true;

    try {
      let elapsedSeconds = 0;
      if (current.deadlineAt) {
        const totalAllowed = (current.timeLimitMinutes || 130) * 60;
        const remaining = Math.max(0, Math.ceil((current.deadlineAt - Date.now()) / 1000));
        elapsedSeconds = Math.min(
          totalAllowed,
          Math.max(Number(current.timeSpentSeconds) || 0, totalAllowed - remaining)
        );
      } else {
        const tracked = Math.max(0, Number(current.timeSpentSeconds) || 0);
        if (tracked > 0) {
          elapsedSeconds = tracked;
        } else {
          const wallDelta = Math.max(0, Math.round((Date.now() - (current.startTime || Date.now())) / 1000));
          elapsedSeconds = wallDelta < 6 * 3600 ? wallDelta : 0;
        }
      }

      const results = calculateQuizResults(
        current.questions,
        current.userAnswers,
        elapsedSeconds,
        current.mode,
        current.flaggedQuestions || {}
      );

      // Attach exam metadata
      results.examTitle = current.examTitle;
      results.examSet = current.examSet;
      results.isFinalTest = current.isFinalTest;
      results.timeLimitMinutes = current.timeLimitMinutes ?? null;

      saveExamAttempt(results);
      clearActiveSession();
      syncActiveSession(null);

      setLastResult(results);
      if (onSessionCompleted) {
        onSessionCompleted(results);
      }
      return results;
    } finally {
      isSubmittingRef.current = false;
    }
  }, [onSessionCompleted, syncActiveSession]);

  // Retake exam
  const retakeExam = useCallback((result) => {
    if (!result || !Array.isArray(allExamQuestions) || allExamQuestions.length === 0) {
      return null;
    }
    if (result.isFinalTest) {
      const byConcept = new Map();
      allExamQuestions.forEach(q => {
        const cId = q.conceptId || q.id;
        if (!byConcept.has(cId)) byConcept.set(cId, []);
        byConcept.get(cId).push(q);
      });
      const sample = [];
      byConcept.forEach(vars => sample.push(vars[Math.floor(Math.random() * vars.length)]));
      for (let i = sample.length - 1; i > 0; i--) {
        const j = Math.floor(Math.random() * (i + 1));
        [sample[i], sample[j]] = [sample[j], sample[i]];
      }
      return startQuiz({
        mode: result.mode || 'timed',
        questions: sample.slice(0, 65),
        timeLimitMinutes: result.mode === 'timed' ? 130 : null,
        examTitle: "Final Test (65 Unique Exam Concepts)",
        examSet: null,
        isFinalTest: true
      });
    }

    let retakeQs = result.examSet
      ? allExamQuestions.filter(q => q.examSet === result.examSet)
      : [];

    if (!result.examSet && Array.isArray(result.questionDetails) && result.questionDetails.length > 0) {
      const bankMap = new Map(allExamQuestions.map(q => [q.id, q]));
      retakeQs = result.questionDetails.map(q => bankMap.get(q.id)).filter(Boolean);
    }

    if (retakeQs.length === 0) {
      retakeQs = allExamQuestions;
    }

    const defaultMinutes = result.examSet
      ? 130
      : (result.timeLimitMinutes || Math.max(10, Math.round(retakeQs.length * 2)));

    return startQuiz({
      mode: result.mode || 'timed',
      questions: retakeQs,
      timeLimitMinutes: result.mode === 'timed' ? defaultMinutes : null,
      examTitle: result.examTitle || 'Practice Exam',
      examSet: result.examSet || null,
      isFinalTest: false
    });
  }, [allExamQuestions, startQuiz]);

  // Discard active session
  const discardActiveSession = useCallback(() => {
    if (window.confirm("Are you sure you want to discard your ongoing quiz session?")) {
      clearActiveSession();
      syncActiveSession(null);
      return true;
    }
    return false;
  }, [syncActiveSession]);

  // Review past attempt
  const reviewPastAttempt = useCallback((attempt) => {
    if (!attempt) return null;
    const hydrated = rehydrateAttempt(attempt, allExamQuestions);
    setLastResult(hydrated);
    setReviewFilter('all');
    return hydrated;
  }, [allExamQuestions]);

  return {
    activeSession,
    lastResult,
    reviewFilter,
    setReviewFilter,
    setLastResult,
    startQuiz,
    updateAnswers,
    updateCurrentIndex,
    updateTimeSpent,
    toggleFlag,
    flushSession,
    submitQuiz,
    retakeExam,
    discardActiveSession,
    reviewPastAttempt
  };
}
