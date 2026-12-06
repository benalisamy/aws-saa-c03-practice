import React, { useState, useEffect, useRef, useCallback } from 'react';
import {
  Flag,
  Layers,
  ChevronLeft,
  ChevronRight,
  CheckCircle2,
  XCircle,
  AlertTriangle,
  ExternalLink,
  RotateCcw,
  Check,
  ArrowLeft
} from 'lucide-react';
import QuizTimer from './QuizTimer';
import QuestionPalette from './QuestionPalette';

export default function QuizView({
  quizSession,
  onUpdateAnswers,
  onUpdateCurrentIndex,
  onUpdateTimeSpent,
  onToggleFlag,
  onSubmitQuiz,
  onQuitQuiz
}) {
  const {
    id: sessionId,
    questions = [],
    mode,
    timeLimitMinutes,
    userAnswers = {},
    flaggedQuestions = {},
    timeSpentSeconds,
    deadlineAt
  } = quizSession || {};

  const initialIdx = Math.min(
    Math.max(0, Number(quizSession?.currentIndex) || 0),
    Math.max(0, questions.length - 1)
  );
  const [currentIndex, setCurrentIndex] = useState(initialIdx);
  const [isPaletteOpen, setIsPaletteOpen] = useState(false);
  const [isSubmitModalOpen, setIsSubmitModalOpen] = useState(false);
  const [isPaused, setIsPaused] = useState(false);
  const [reviewedQuestionIds, setReviewedQuestionIds] = useState({});

  const hasSubmittedRef = useRef(false);
  const submitModalRef = useRef(null);
  const submitPrevFocusRef = useRef(null);
  const reviewElapsedRef = useRef(Math.max(0, Number(timeSpentSeconds) || 0));
  const onUpdateTimeSpentRef = useRef(onUpdateTimeSpent);

  useEffect(() => {
    onUpdateTimeSpentRef.current = onUpdateTimeSpent;
  }, [onUpdateTimeSpent]);

  useEffect(() => {
    hasSubmittedRef.current = false;
    reviewElapsedRef.current = Math.max(0, Number(quizSession?.timeSpentSeconds) || 0);
    setCurrentIndex(
      Math.min(
        Math.max(0, Number(quizSession?.currentIndex) || 0),
        Math.max(0, questions.length - 1)
      )
    );
    setReviewedQuestionIds({});
    setIsPaletteOpen(false);
    setIsSubmitModalOpen(false);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [sessionId]);

  // Track active elapsed time in review mode so refresh (F5) preserves duration accurately
  useEffect(() => {
    if (mode !== 'review' || !sessionId) return;
    const interval = setInterval(() => {
      reviewElapsedRef.current += 1;
      if (onUpdateTimeSpentRef.current) {
        onUpdateTimeSpentRef.current(reviewElapsedRef.current);
      }
    }, 1000);
    return () => clearInterval(interval);
  }, [mode, sessionId]);

  const goToQuestion = useCallback((nextIndex) => {
    if (!questions.length) return;
    const clamped = Math.min(Math.max(0, nextIndex), questions.length - 1);
    setCurrentIndex(clamped);
    if (onUpdateCurrentIndex) {
      onUpdateCurrentIndex(clamped);
    }
  }, [questions.length, onUpdateCurrentIndex]);

  const handleSafeSubmit = useCallback(() => {
    if (hasSubmittedRef.current) return;
    hasSubmittedRef.current = true;
    setIsSubmitModalOpen(false);
    onSubmitQuiz();
  }, [onSubmitQuiz]);

  const currentQ = questions[currentIndex];
  const currentSelected = currentQ ? (userAnswers[currentQ.id] || []) : [];
  const isFlagged = currentQ ? !!flaggedQuestions[currentQ.id] : false;
  const isMultiple = currentQ ? (currentQ.isMultipleChoice || (currentQ.correctAnswers && currentQ.correctAnswers.length > 1)) : false;
  const maxSelections = currentQ?.correctAnswers ? currentQ.correctAnswers.length : 1;

  // In review mode, reveal explanation only once all required selections are made (e.g., both choices for Select TWO)
  const isAnswerRevealed = Boolean(
    currentQ &&
    mode === 'review' &&
    (reviewedQuestionIds[currentQ.id] || currentSelected.length >= maxSelections)
  );

  const handleOptionClick = useCallback((optionId) => {
    if (isPaused || !currentQ) return;

    let newSelected;
    if (isMultiple) {
      if (currentSelected.includes(optionId)) {
        newSelected = currentSelected.filter(id => id !== optionId);
      } else {
        if (currentSelected.length >= maxSelections) {
          // Automatic rolling selection: drop oldest selection to maintain max allowed
          newSelected = [...currentSelected.slice(1), optionId];
        } else {
          newSelected = [...currentSelected, optionId];
        }
      }
    } else {
      newSelected = [optionId];
    }

    onUpdateAnswers(currentQ.id, newSelected, currentIndex);

    if (mode === 'review' && newSelected.length >= maxSelections) {
      setReviewedQuestionIds(prev => ({ ...prev, [currentQ.id]: true }));
    }
  }, [isPaused, currentQ, isMultiple, currentSelected, maxSelections, onUpdateAnswers, currentIndex, mode]);

  // Submit confirmation modal focus management & Tab trapping
  useEffect(() => {
    if (!isSubmitModalOpen) return;

    submitPrevFocusRef.current = document.activeElement;
    const focusable = submitModalRef.current?.querySelectorAll('button:not([disabled])');
    if (focusable && focusable.length > 0) {
      focusable[0].focus();
    }

    const handleModalTab = (e) => {
      if (e.key !== 'Tab' || !submitModalRef.current) return;
      const items = submitModalRef.current.querySelectorAll('button:not([disabled])');
      if (items.length === 0) return;
      const first = items[0];
      const last = items[items.length - 1];
      if (e.shiftKey && document.activeElement === first) {
        e.preventDefault();
        last.focus();
      } else if (!e.shiftKey && document.activeElement === last) {
        e.preventDefault();
        first.focus();
      }
    };

    window.addEventListener('keydown', handleModalTab);
    return () => {
      window.removeEventListener('keydown', handleModalTab);
      if (submitPrevFocusRef.current && typeof submitPrevFocusRef.current.focus === 'function') {
        submitPrevFocusRef.current.focus();
      }
    };
  }, [isSubmitModalOpen]);

  // Keyboard navigation & shortcuts (ignores OS/browser modifier combos like Ctrl+C / Ctrl+F)
  useEffect(() => {
    const handleKeyDown = (e) => {
      if (!currentQ) return;
      if (e.ctrlKey || e.metaKey || e.altKey) return;
      if (e.target.tagName === 'INPUT' || e.target.tagName === 'TEXTAREA' || e.target.tagName === 'SELECT') return;

      if (e.key === 'Escape') {
        if (isSubmitModalOpen) setIsSubmitModalOpen(false);
        if (isPaletteOpen) setIsPaletteOpen(false);
        return;
      }

      if (isSubmitModalOpen || isPaletteOpen || isPaused) return;

      if (e.key === 'ArrowRight' || e.key === 'PageDown') {
        e.preventDefault();
        goToQuestion(currentIndex + 1);
      } else if (e.key === 'ArrowLeft' || e.key === 'PageUp') {
        e.preventDefault();
        goToQuestion(currentIndex - 1);
      } else if (e.key === 'f' || e.key === 'F') {
        e.preventDefault();
        onToggleFlag(currentQ.id);
      } else {
        const keyUpper = e.key.toUpperCase();
        let targetId = null;
        if (['A', 'B', 'C', 'D', 'E', 'F'].includes(keyUpper)) {
          targetId = keyUpper;
        } else if (['1', '2', '3', '4', '5'].includes(e.key)) {
          targetId = String.fromCharCode(64 + parseInt(e.key, 10));
        }

        if (targetId && currentQ.options?.some(o => o.id === targetId)) {
          e.preventDefault();
          handleOptionClick(targetId);
        }
      }
    };

    window.addEventListener('keydown', handleKeyDown);
    return () => window.removeEventListener('keydown', handleKeyDown);
  }, [isSubmitModalOpen, isPaletteOpen, isPaused, currentQ, currentIndex, goToQuestion, onToggleFlag, handleOptionClick]);

  if (!questions.length || !currentQ) {
    return (
      <div className="max-w-2xl mx-auto px-6 py-20 text-center space-y-4">
        <AlertTriangle className="w-8 h-8 text-accent mx-auto" />
        <h2 className="font-serif text-2xl font-medium text-ink">No Questions Available</h2>
        <p className="text-sm text-ink-secondary">
          This exam session contains no valid questions. Return to the workspace to start a new exam set.
        </p>
        <button
          type="button"
          onClick={onQuitQuiz}
          className="px-5 py-2.5 rounded-lg bg-ink text-canvas font-medium text-sm"
        >
          Return to Exams
        </button>
      </div>
    );
  }

  const handleClearSelection = () => {
    onUpdateAnswers(currentQ.id, [], currentIndex);
    if (mode === 'review') {
      setReviewedQuestionIds(prev => ({ ...prev, [currentQ.id]: false }));
    }
  };

  const totalQuestions = questions.length;
  const answeredCount = Object.keys(userAnswers).filter(k => (userAnswers[k] || []).length > 0).length;
  const flaggedCount = Object.keys(flaggedQuestions).filter(k => flaggedQuestions[k]).length;
  const unansweredCount = totalQuestions - answeredCount;
  const progressPercent = totalQuestions > 0 ? Math.round((answeredCount / totalQuestions) * 100) : 0;

  return (
    <div className="min-h-screen bg-canvas flex flex-col">

      {/* Slim Sticky Exam Header */}
      <header className="sticky top-0 z-30 bg-canvas/95 backdrop-blur border-b border-line">
        <div className="max-w-4xl mx-auto px-6 sm:px-10 h-14 flex items-center justify-between gap-3">
          <div className="flex items-center gap-3 min-w-0">
            <button
              type="button"
              onClick={onQuitQuiz}
              className="inline-flex items-center gap-1.5 text-xs sm:text-sm font-medium text-ink-secondary hover:text-ink transition-colors"
              title="Pause and exit to dashboard"
            >
              <ArrowLeft className="w-4 h-4" />
              <span>Exit</span>
            </button>
            <span className="h-4 w-px bg-line" />
            <span
              className="text-xs sm:text-sm font-mono font-medium text-ink tabular-nums"
              aria-live="polite"
            >
              {currentIndex + 1} / {totalQuestions}
            </span>
            <span className="hidden sm:inline-block px-2 py-0.5 rounded bg-sidebar border border-line text-[11px] font-medium text-ink-secondary">
              {mode === 'timed' ? 'Timed' : 'Review'}
            </span>
          </div>

          <div className="flex items-center gap-2">
            {mode === 'timed' && timeLimitMinutes && (
              <QuizTimer
                deadlineAt={deadlineAt}
                initialSeconds={timeLimitMinutes * 60 - (timeSpentSeconds || 0)}
                onTick={(remaining) => {
                  if (onUpdateTimeSpent && timeLimitMinutes) {
                    onUpdateTimeSpent(Math.max(0, timeLimitMinutes * 60 - remaining));
                  }
                }}
                onTimeExpired={handleSafeSubmit}
                isPaused={isPaused}
                setIsPaused={setIsPaused}
                allowPause={false}
              />
            )}

            <button
              type="button"
              onClick={() => setIsPaletteOpen(true)}
              className="px-2.5 py-1.5 rounded-md bg-sidebar hover:bg-subtle border border-line text-ink-secondary hover:text-ink text-xs font-medium flex items-center gap-1.5 transition-colors"
              title="Question Navigator"
            >
              <Layers className="w-3.5 h-3.5" />
              <span className="hidden sm:inline">Navigator</span>
            </button>

            <button
              type="button"
              onClick={() => onToggleFlag(currentQ.id)}
              className={`px-2.5 py-1.5 rounded-md border text-xs font-medium flex items-center gap-1.5 transition-colors ${
                isFlagged
                  ? 'bg-accent/12 text-accent border-accent/40'
                  : 'bg-sidebar border-line text-ink-secondary hover:text-ink hover:bg-subtle'
              }`}
              title="Flag question for review (F)"
            >
              <Flag className={`w-3.5 h-3.5 ${isFlagged ? 'fill-current' : ''}`} />
              <span className="hidden sm:inline">{isFlagged ? 'Flagged' : 'Flag'}</span>
            </button>

            <button
              type="button"
              onClick={() => setIsSubmitModalOpen(true)}
              className="px-3.5 py-1.5 rounded-md bg-ink hover:opacity-85 text-canvas font-medium text-xs transition-opacity"
            >
              Submit
            </button>
          </div>
        </div>

        {/* Hairline 2px Progress Indicator */}
        <div className="w-full h-[2px] bg-subtle">
          <div
            className="h-full bg-accent transition-all duration-300"
            style={{ width: `${progressPercent}%` }}
          />
        </div>
      </header>

      {/* Open Reading Surface (Book / Documentation Layout) */}
      <div className="flex-1 max-w-3xl w-full mx-auto px-6 sm:px-10 py-10 sm:py-14 space-y-8">

        {/* Neutral Exam Meta Header (Zero spoilers before submission/answer reveal) */}
        <div className="flex flex-wrap items-center justify-between gap-2">
          <span className="text-xs font-mono uppercase tracking-[0.12em] text-ink-muted">
            Scenario {currentIndex + 1} of {totalQuestions} · {isMultiple ? 'Multiple Response' : 'Single Choice'}
          </span>
          {isFlagged && (
            <span className="inline-flex items-center gap-1.5 text-xs font-medium text-accent">
              <Flag className="w-3 h-3 fill-current" />
              Flagged for Review
            </span>
          )}
        </div>

        {/* Scenario Prose Directly on Canvas */}
        <p className="text-[16.5px] sm:text-[17px] leading-[1.8] text-ink whitespace-pre-line font-normal">
          {currentQ.scenario}
        </p>

        {/* Question Prompt */}
        <div className="space-y-2.5">
          <h2 className="text-[17px] sm:text-lg font-semibold text-ink leading-snug">
            {currentQ.question}
          </h2>

          {isMultiple && (
            <p className={`inline-flex items-center px-2.5 py-1 rounded-md border text-xs font-medium ${
              currentSelected.length === maxSelections
                ? 'bg-emerald-500/10 border-emerald-500/30 text-emerald-700 dark:text-emerald-400'
                : 'bg-sidebar border-line text-ink-secondary'
            }`}>
              Choose {maxSelections} options · {currentSelected.length}/{maxSelections} selected
            </p>
          )}
        </div>

        {/* Options List */}
        <div
          className="space-y-3 pt-1"
          role={isMultiple ? "group" : "radiogroup"}
          aria-label={isMultiple ? "Select multiple correct answers" : "Select one correct answer"}
        >
          {currentQ.options.map(option => {
            const isSelected = currentSelected.includes(option.id);
            const isCorrect = currentQ.correctAnswers.includes(option.id);

            let containerStyle = "border-line bg-canvas hover:bg-sidebar hover:border-line-strong text-ink";
            let badgeStyle = "bg-sidebar text-ink-secondary border-line";

            if (isSelected) {
              containerStyle = "border-ink bg-sidebar text-ink ring-1 ring-ink/15";
              badgeStyle = "bg-ink text-canvas border-ink font-semibold";
            }

            if (isAnswerRevealed) {
              if (isCorrect) {
                containerStyle = "border-emerald-600/60 bg-emerald-500/8 text-ink";
                badgeStyle = "bg-emerald-600 text-white font-semibold border-emerald-600";
              } else if (isSelected && !isCorrect) {
                containerStyle = "border-rose-600/60 bg-rose-500/8 text-ink";
                badgeStyle = "bg-rose-600 text-white font-semibold border-rose-600";
              }
            }

            return (
              <div
                key={option.id}
                role={isMultiple ? "checkbox" : "radio"}
                aria-checked={isSelected}
                tabIndex={0}
                onKeyDown={(e) => {
                  if (e.key === ' ' || e.key === 'Enter') {
                    e.preventDefault();
                    handleOptionClick(option.id);
                  }
                }}
                onClick={() => handleOptionClick(option.id)}
                className={`flex items-start gap-4 p-4 sm:p-5 rounded-lg border cursor-pointer transition-colors focus:outline-none focus:ring-2 focus:ring-accent/40 ${containerStyle}`}
              >
                <div className={`w-7 h-7 rounded-md border flex items-center justify-center text-xs font-mono shrink-0 mt-0.5 transition-colors ${badgeStyle}`}>
                  {isAnswerRevealed && isCorrect ? (
                    <Check className="w-4 h-4 stroke-[2.5]" />
                  ) : isAnswerRevealed && isSelected && !isCorrect ? (
                    <XCircle className="w-4 h-4 stroke-[2.5]" />
                  ) : (
                    option.id
                  )}
                </div>

                <div className="text-[15.5px] leading-relaxed flex-1 pt-0.5">
                  {option.text}
                </div>
              </div>
            );
          })}
        </div>

        {/* Review Mode Explanation */}
        {isAnswerRevealed && currentQ.explanation && (
          <div className="mt-10 pt-10 border-t border-line space-y-6">

            <div className="space-y-3">
              <div className="flex flex-wrap items-center gap-2 text-xs">
                <span className="font-mono uppercase tracking-wider text-emerald-700 dark:text-emerald-400 font-medium">
                  Architecture Explanation
                </span>
                <span className="text-ink-muted">·</span>
                <span className="text-ink-secondary">{currentQ.domain}</span>
              </div>

              <h3 className="font-serif text-2xl font-medium text-ink tracking-tight">
                {currentQ.title}
              </h3>

              {currentQ.services && currentQ.services.length > 0 && (
                <div className="flex flex-wrap items-center gap-1.5">
                  {currentQ.services.map(svc => (
                    <span key={svc} className="px-2.5 py-0.5 rounded-md text-xs bg-sidebar text-ink-secondary border border-line">
                      {svc}
                    </span>
                  ))}
                </div>
              )}
            </div>

            <div className="bg-sidebar border border-line rounded-lg p-5 text-[15px] text-ink-secondary leading-relaxed">
              <span className="font-semibold text-ink block mb-1">Summary</span>
              {currentQ.explanation.summary}
            </div>

            <div className="border-l-2 border-emerald-600 pl-4 py-1 space-y-1.5">
              <h4 className="text-xs font-mono font-medium text-emerald-700 dark:text-emerald-400 uppercase tracking-wider flex items-center gap-1.5">
                <CheckCircle2 className="w-3.5 h-3.5" />
                <span>Why the correct answer works</span>
              </h4>
              <p className="text-[15px] text-ink leading-relaxed">
                {currentQ.explanation.correctReason}
              </p>
            </div>

            {currentQ.explanation.incorrectReasons && (
              <div className="space-y-2.5">
                <h4 className="text-xs font-mono font-medium text-rose-700 dark:text-rose-400 uppercase tracking-wider flex items-center gap-1.5">
                  <XCircle className="w-3.5 h-3.5" />
                  <span>Why the other options fall short</span>
                </h4>
                <div className="divide-y divide-line border-y border-line">
                  {Object.entries(currentQ.explanation.incorrectReasons)
                    .sort(([a], [b]) => a.localeCompare(b))
                    .map(([optId, reason]) => (
                    <div key={optId} className="py-3.5 text-sm text-ink-secondary leading-relaxed">
                      <span className="font-mono font-semibold text-rose-700 dark:text-rose-400 mr-2">
                        Option {optId}:
                      </span>
                      {reason}
                    </div>
                  ))}
                </div>
              </div>
            )}

            {currentQ.explanation.cheatSheet && (
              <div className="border-l-2 border-accent pl-4 py-1 space-y-2">
                <h4 className="text-xs font-mono font-medium text-accent uppercase tracking-wider">
                  Key Takeaways
                </h4>
                <ul className="list-disc list-inside space-y-1 text-sm text-ink-secondary">
                  {currentQ.explanation.cheatSheet.map((tip, idx) => (
                    <li key={idx} className="leading-relaxed">{tip}</li>
                  ))}
                </ul>
              </div>
            )}

            {currentQ.explanation.awsDocLink && (
              <div className="pt-1">
                <a
                  href={currentQ.explanation.awsDocLink}
                  target="_blank"
                  rel="noreferrer"
                  className="inline-flex items-center gap-1.5 text-sm font-medium text-accent hover:underline"
                >
                  <ExternalLink className="w-3.5 h-3.5" />
                  <span>Official AWS Documentation</span>
                </a>
              </div>
            )}

          </div>
        )}

        {/* Bottom Navigation Bar */}
        <div className="pt-8 mt-4 border-t border-line flex items-center justify-between gap-3">
          <button
            type="button"
            onClick={() => goToQuestion(currentIndex - 1)}
            disabled={currentIndex === 0}
            className="px-4 py-2 rounded-lg border border-line hover:bg-subtle disabled:opacity-40 disabled:cursor-not-allowed text-sm font-medium text-ink flex items-center gap-1.5 transition-colors"
            title="Previous Question (Left Arrow)"
          >
            <ChevronLeft className="w-4 h-4" />
            <span>Previous</span>
          </button>

          {currentSelected.length > 0 && (
            <button
              type="button"
              onClick={handleClearSelection}
              className="text-xs text-ink-muted hover:text-ink flex items-center gap-1.5 transition-colors px-3 py-2"
            >
              <RotateCcw className="w-3.5 h-3.5" />
              <span>Clear choice</span>
            </button>
          )}

          <div>
            {currentIndex < totalQuestions - 1 ? (
              <button
                type="button"
                onClick={() => goToQuestion(currentIndex + 1)}
                className="px-5 py-2 rounded-lg bg-ink hover:opacity-85 text-canvas text-sm font-medium flex items-center gap-1.5 transition-opacity"
                title="Next Question (Right Arrow)"
              >
                <span>Next</span>
                <ChevronRight className="w-4 h-4" />
              </button>
            ) : (
              <button
                type="button"
                onClick={() => setIsSubmitModalOpen(true)}
                className="px-5 py-2 rounded-lg bg-emerald-600 hover:bg-emerald-500 text-white text-sm font-medium flex items-center gap-1.5 transition-colors"
              >
                <span>Finish Exam</span>
                <CheckCircle2 className="w-4 h-4" />
              </button>
            )}
          </div>
        </div>

        {/* Subtle Keyboard Shortcuts Footer */}
        <div className="hidden sm:flex items-center justify-center gap-4 text-xs text-ink-muted font-mono pt-2">
          <span>A–E / 1–5 Select</span>
          <span>·</span>
          <span>← / → Navigate</span>
          <span>·</span>
          <span>F Flag</span>
          <span>·</span>
          <span>Esc Close modal</span>
        </div>

      </div>

      {/* Question Palette Modal */}
      <QuestionPalette
        questions={questions}
        currentIndex={currentIndex}
        onSelectIndex={goToQuestion}
        userAnswers={userAnswers}
        flaggedQuestions={flaggedQuestions}
        isOpen={isPaletteOpen}
        onClose={() => setIsPaletteOpen(false)}
      />

      {/* Submit Confirmation Modal */}
      {isSubmitModalOpen && (
        <div
          className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-black/40 backdrop-blur-xs"
          role="dialog"
          aria-modal="true"
          aria-labelledby="submit-modal-title"
        >
          <div
            ref={submitModalRef}
            className="bg-canvas border border-line rounded-xl w-full max-w-md p-6 sm:p-7 space-y-6 shadow-xl"
          >
            <div className="space-y-1">
              <h3 id="submit-modal-title" className="font-serif text-xl font-medium text-ink">
                Submit Exam?
              </h3>
              <p className="text-sm text-ink-secondary">
                Confirm your completion status before grading.
              </p>
            </div>

            <div className="bg-sidebar rounded-lg p-4 border border-line space-y-2.5 text-sm">
              <div className="flex justify-between items-center text-ink-secondary">
                <span>Total questions</span>
                <span className="font-mono font-medium text-ink tabular-nums">{totalQuestions}</span>
              </div>
              <div className="flex justify-between items-center text-ink-secondary">
                <span>Answered</span>
                <span className="font-mono font-medium text-emerald-700 dark:text-emerald-400 tabular-nums">{answeredCount}</span>
              </div>
              <div className="flex justify-between items-center text-ink-secondary">
                <span>Unanswered</span>
                <span className={`font-mono font-medium tabular-nums ${unansweredCount > 0 ? 'text-rose-700 dark:text-rose-400' : 'text-ink-muted'}`}>
                  {unansweredCount}
                </span>
              </div>
              <div className="flex justify-between items-center text-ink-secondary">
                <span>Flagged</span>
                <span className={`font-mono font-medium tabular-nums ${flaggedCount > 0 ? 'text-accent' : 'text-ink-muted'}`}>
                  {flaggedCount}
                </span>
              </div>
            </div>

            {unansweredCount > 0 && (
              <p className="text-xs text-rose-700 dark:text-rose-400 leading-relaxed bg-rose-500/8 p-3 rounded-lg border border-rose-500/25">
                {unansweredCount} unanswered question{unansweredCount > 1 ? 's' : ''} will be scored as incorrect.
              </p>
            )}

            <div className="flex items-center justify-end gap-3 pt-1">
              <button
                type="button"
                onClick={() => setIsSubmitModalOpen(false)}
                className="px-4 py-2 rounded-lg border border-line hover:bg-subtle text-sm font-medium text-ink transition-colors"
              >
                Return
              </button>
              <button
                type="button"
                onClick={handleSafeSubmit}
                className="px-5 py-2 rounded-lg bg-ink hover:opacity-85 text-canvas text-sm font-medium transition-opacity"
              >
                Confirm &amp; Submit
              </button>
            </div>
          </div>
        </div>
      )}

    </div>
  );
}
