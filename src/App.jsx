import React, { useState, useEffect, useCallback, useRef, lazy, Suspense } from 'react';
import Navbar from './components/Navbar';
import HomeView from './components/HomeView';
import QuizView from './components/QuizView';

// Code-splitting via React.lazy for secondary and heavy views
const ResultsView = lazy(() => import('./components/ResultsView'));
const ReviewView = lazy(() => import('./components/ReviewView'));
const FlashcardsView = lazy(() => import('./components/FlashcardsView'));
const StudyGuideView = lazy(() => import('./components/StudyGuideView'));
const TopicDrillsView = lazy(() => import('./components/TopicDrillsView'));

import { useExamSettings } from './hooks/useExamSettings';
import { useExamHistory } from './hooks/useExamHistory';
import { useExamSession } from './hooks/useExamSession';

const VALID_VIEWS = new Set(['home', 'quiz', 'results', 'review', 'drills', 'flashcards', 'studyGuide']);

export default function App() {
  const [currentView, setCurrentView] = useState('home');
  const [allExamQuestions, setAllExamQuestions] = useState([]);
  const [isBankLoading, setIsBankLoading] = useState(true);
  const [bankLoadError, setBankLoadError] = useState(null);

  const loadQuestionsBank = useCallback(() => {
    setIsBankLoading(true);
    setBankLoadError(null);
    import('./data/examQuestions.json')
      .then(mod => {
        const data = mod.default || mod;
        if (!Array.isArray(data) || data.length === 0) {
          throw new Error("Question bank payload is empty or invalid.");
        }
        setAllExamQuestions(data);
        setIsBankLoading(false);
      })
      .catch(err => {
        console.error("Failed to load exam questions bank asynchronously", err);
        setBankLoadError(err?.message || "Unable to load practice exam question bank.");
        setIsBankLoading(false);
      });
  }, []);

  useEffect(() => {
    loadQuestionsBank();
  }, [loadQuestionsBank]);

  const { isDark, toggleTheme, randomSettings, handleToggleRandomSetting } = useExamSettings();
  const { examHistory, stats, refreshHistory } = useExamHistory();

  const {
    activeSession,
    lastResult,
    reviewFilter,
    setReviewFilter,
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
  } = useExamSession({
    allExamQuestions,
    isBankLoading,
    randomSettings,
    onSessionCompleted: () => {
      refreshHistory();
    }
  });

  // Synchronous state refs for popstate and History API navigation guards
  const currentViewRef = useRef(currentView);
  const activeSessionRef = useRef(activeSession);
  const lastResultRef = useRef(lastResult);

  useEffect(() => {
    currentViewRef.current = currentView;
  }, [currentView]);

  useEffect(() => {
    activeSessionRef.current = activeSession;
  }, [activeSession]);

  useEffect(() => {
    lastResultRef.current = lastResult;
  }, [lastResult]);

  const resolveSafeView = useCallback((
    requestedView,
    {
      hasSession = Boolean(activeSessionRef.current),
      hasResult = Boolean(lastResultRef.current)
    } = {}
  ) => {
    if (!VALID_VIEWS.has(requestedView)) {
      return 'home';
    }
    if (requestedView === 'quiz' && !hasSession) {
      return hasResult ? 'results' : 'home';
    }
    if ((requestedView === 'results' || requestedView === 'review') && !hasResult) {
      return 'home';
    }
    return requestedView;
  }, []);

  const navigateToView = useCallback((nextView, { replace = false, hasSession, hasResult } = {}) => {
    const safeView = resolveSafeView(nextView, { hasSession, hasResult });
    setCurrentView(safeView);
    if (replace) {
      window.history.replaceState({ view: safeView }, '', '');
    } else if (window.history.state?.view !== safeView) {
      window.history.pushState({ view: safeView }, '', '');
    }
  }, [resolveSafeView]);

  useEffect(() => {
    // Normalize initial history entry on mount because initial React view is always 'home'
    window.history.replaceState({ view: 'home' }, '', '');

    const handlePopState = (e) => {
      const requestedView = e.state?.view || 'home';
      const active = currentViewRef.current;

      if (active === 'quiz' && activeSessionRef.current) {
        if (window.confirm("Do you want to pause your exam and return to the dashboard? Your progress is saved.")) {
          flushSession();
          const safeTarget = resolveSafeView(
            requestedView === 'quiz' ? 'home' : requestedView,
            { hasSession: Boolean(activeSessionRef.current), hasResult: Boolean(lastResultRef.current) }
          );
          if (safeTarget !== requestedView) {
            window.history.replaceState({ view: safeTarget }, '', '');
          }
          setCurrentView(safeTarget);
        } else {
          // Restore quiz entry if exit canceled
          window.history.pushState({ view: 'quiz' }, '', '');
        }
        return;
      }

      const safeTarget = resolveSafeView(requestedView);
      if (safeTarget !== requestedView) {
        window.history.replaceState({ view: safeTarget }, '', '');
      }
      setCurrentView(safeTarget);
    };

    window.addEventListener('popstate', handlePopState);
    return () => window.removeEventListener('popstate', handlePopState);
  }, [resolveSafeView, flushSession]);

  // Declarative safety guard against impossible view combinations
  const effectiveView = resolveSafeView(currentView, {
    hasSession: Boolean(activeSession),
    hasResult: Boolean(lastResult)
  });

  useEffect(() => {
    if (effectiveView !== currentView) {
      setCurrentView(effectiveView);
      window.history.replaceState({ view: effectiveView }, '', '');
    }
  }, [effectiveView, currentView]);

  // Actions
  const handleStartExam = (config) => {
    const session = startQuiz(config);
    if (session) {
      activeSessionRef.current = session;
      navigateToView('quiz', { hasSession: true });
    }
  };

  const handleSubmitExam = () => {
    const results = submitQuiz();
    if (results) {
      activeSessionRef.current = null;
      lastResultRef.current = results;
      // Replace the finished quiz history entry so browser Back from results returns cleanly to Home
      navigateToView('results', { replace: true, hasSession: false, hasResult: true });
    }
  };

  const handleRetakeExam = (result) => {
    const session = retakeExam(result);
    if (session) {
      activeSessionRef.current = session;
      navigateToView('quiz', { hasSession: true });
    }
  };

  const handleReviewPast = (attempt) => {
    const hydrated = reviewPastAttempt(attempt);
    if (hydrated) {
      lastResultRef.current = hydrated;
      navigateToView('review', { hasResult: true });
    }
  };

  const handleResumeSession = () => {
    const session = activeSessionRef.current || activeSession;
    if (!session) return;
    if (session.mode === 'timed' && session.deadlineAt && session.deadlineAt <= Date.now()) {
      handleSubmitExam();
      return;
    }
    navigateToView('quiz', { hasSession: true });
  };

  const handleDiscardActiveSession = () => {
    if (discardActiveSession()) {
      activeSessionRef.current = null;
    }
  };

  const handleQuitExam = () => {
    if (window.confirm("Do you want to save your progress and return to the dashboard? You can resume anytime.")) {
      flushSession();
      navigateToView('home');
    }
  };

  return (
    <div className="min-h-screen bg-canvas text-ink flex flex-col lg:flex-row font-sans">

      <Navbar
        currentView={effectiveView}
        setView={navigateToView}
        activeSession={activeSession}
        onResumeSession={handleResumeSession}
        onQuitExam={handleQuitExam}
        isDark={isDark}
        toggleTheme={toggleTheme}
        stats={stats}
      />

      <div className="flex-1 min-w-0 flex flex-col min-h-screen">
        <main className="flex-1">
          {effectiveView === 'home' && (
            <HomeView
              onStartQuiz={handleStartExam}
              examHistory={examHistory}
              onReviewPastAttempt={handleReviewPast}
              activeSession={activeSession}
              onResumeActiveSession={handleResumeSession}
              onDiscardActiveSession={handleDiscardActiveSession}
              stats={stats}
              allQuestions={allExamQuestions}
              isBankLoading={isBankLoading}
              bankLoadError={bankLoadError}
              onRetryLoadBank={loadQuestionsBank}
              setView={navigateToView}
              randomSettings={randomSettings}
              onToggleRandomSetting={handleToggleRandomSetting}
            />
          )}

          {effectiveView === 'quiz' && activeSession && (
            <QuizView
              key={activeSession.id}
              quizSession={activeSession}
              onUpdateAnswers={updateAnswers}
              onUpdateCurrentIndex={updateCurrentIndex}
              onUpdateTimeSpent={updateTimeSpent}
              onToggleFlag={toggleFlag}
              onSubmitQuiz={handleSubmitExam}
              onQuitQuiz={handleQuitExam}
            />
          )}

          <Suspense fallback={
            <div className="flex items-center justify-center min-h-[50vh]">
              <div className="flex flex-col items-center gap-3 text-ink-muted text-sm">
                <div className="w-6 h-6 border-2 border-accent border-t-transparent rounded-full animate-spin"></div>
                <span>Loading module...</span>
              </div>
            </div>
          }>
            {effectiveView === 'results' && lastResult && (
              <ResultsView
                result={lastResult}
                onReviewAll={() => {
                  setReviewFilter('all');
                  navigateToView('review');
                }}
                onReviewIncorrect={() => {
                  setReviewFilter('incorrect');
                  navigateToView('review');
                }}
                onRetake={() => handleRetakeExam(lastResult)}
                onGoHome={() => navigateToView('home')}
              />
            )}

            {effectiveView === 'review' && lastResult && (
              <ReviewView
                result={lastResult}
                initialFilter={reviewFilter}
                onBackToResults={() => navigateToView('results', { replace: true })}
                onGoHome={() => navigateToView('home')}
                onRetake={() => handleRetakeExam(lastResult)}
              />
            )}

            {effectiveView === 'drills' && (
              <TopicDrillsView
                onBackToHome={() => navigateToView('home')}
              />
            )}

            {effectiveView === 'flashcards' && (
              <FlashcardsView
                onBackToHome={() => navigateToView('home')}
              />
            )}

            {effectiveView === 'studyGuide' && (
              <StudyGuideView
                onBackToHome={() => navigateToView('home')}
              />
            )}
          </Suspense>
        </main>

        {effectiveView !== 'quiz' && (
          <footer className="border-t border-line py-7 px-6 sm:px-12 text-xs text-ink-muted">
            <p>AWS Certified Solutions Architect — Associate (SAA-C03) · Practice &amp; Architecture Review</p>
          </footer>
        )}
      </div>

    </div>
  );
}
