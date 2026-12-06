import React, { useEffect } from 'react';
import confetti from 'canvas-confetti';
import {
  CheckCircle2,
  XCircle,
  RotateCcw,
  Eye,
  ArrowLeft,
  AlertCircle,
  ArrowRight
} from 'lucide-react';
import { formatDuration, PASSING_SCORE, PASSING_PERCENTAGE } from '../utils/scoring';

export default function ResultsView({
  result,
  onReviewAll,
  onReviewIncorrect,
  onRetake,
  onGoHome
}) {
  const {
    scaledScore,
    percentage,
    passed,
    correctCount,
    incorrectCount,
    unansweredCount,
    totalQuestions,
    timeSpentSeconds,
    domainStats,
    mode
  } = result;

  useEffect(() => {
    const prefersReducedMotion =
      typeof window !== 'undefined' &&
      window.matchMedia &&
      window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    if (passed && !prefersReducedMotion) {
      confetti({
        particleCount: 100,
        spread: 70,
        origin: { y: 0.6 }
      });
    }
  }, [passed]);

  return (
    <div className="max-w-4xl mx-auto px-6 sm:px-12 py-10 sm:py-16 space-y-12">

      {/* Editorial Report Header + Large Score */}
      <header className="pb-8 border-b border-line space-y-6">
        <div className="flex flex-col sm:flex-row sm:items-end justify-between gap-6">
          <div className="space-y-3 max-w-xl">
            <p className="text-xs font-mono uppercase tracking-[0.14em] text-accent">
              {mode === 'timed' ? 'Timed Practice Report' : 'Review Mode Report'}
            </p>
            <div className="flex items-center gap-3">
              {passed ? (
                <CheckCircle2 className="w-7 h-7 text-emerald-600 dark:text-emerald-400 shrink-0" />
              ) : (
                <XCircle className="w-7 h-7 text-rose-600 dark:text-rose-400 shrink-0" />
              )}
              <h1 className="font-serif text-3xl sm:text-4xl font-medium tracking-tight text-ink">
                {passed ? 'Practice Target Met' : 'Below Practice Target'}
              </h1>
            </div>
            <p className="text-[15px] text-ink-secondary leading-relaxed">
              {passed
                ? `You met the indicative ${PASSING_SCORE}/1000 benchmark. Review explanations to reinforce edge-case trade-offs.`
                : `Keep training toward the ${PASSING_SCORE}/1000 benchmark. Inspect missed scenarios below to strengthen weaker domains.`}
            </p>
          </div>

          <div className="sm:text-right shrink-0">
            <span className="text-xs font-mono uppercase tracking-wider text-ink-muted block">
              Estimated Score
            </span>
            <div className="flex items-baseline sm:justify-end gap-1.5 mt-1">
              <span className={`font-serif text-5xl sm:text-6xl font-medium tabular-nums leading-none ${
                passed ? 'text-emerald-700 dark:text-emerald-400' : 'text-rose-700 dark:text-rose-400'
              }`}>
                {scaledScore}
              </span>
              <span className="text-sm font-mono text-ink-muted">/ 1000</span>
            </div>
            <p className="text-xs font-mono text-ink-secondary tabular-nums mt-2">
              {percentage}% raw accuracy · Benchmark {PASSING_SCORE} (≥ {PASSING_PERCENTAGE}%)
            </p>
          </div>
        </div>

        <div className="p-4 rounded-lg bg-sidebar border border-line text-xs text-ink-secondary leading-relaxed flex items-start gap-2.5">
          <AlertCircle className="w-4 h-4 text-accent shrink-0 mt-0.5" />
          <span>
            <strong className="font-medium text-ink">Scoring note:</strong> Estimated linear score (100–1000) across all {totalQuestions} items ({correctCount}/{totalQuestions} raw accuracy). The official AWS SAA-C03 exam scales 50 scored items (plus 15 unscored items) onto 100–1000 with a 720 passing score.
          </span>
        </div>
      </header>

      {/* Hairline 4-Metric Strip */}
      <div className="grid grid-cols-2 sm:grid-cols-4 gap-6 pb-8 border-b border-line">
        <div>
          <span className="text-xs font-mono uppercase tracking-wider text-ink-muted">Correct</span>
          <div className="text-3xl font-serif font-medium tabular-nums text-emerald-700 dark:text-emerald-400 mt-1">
            {correctCount}
          </div>
          <span className="text-xs text-ink-secondary">of {totalQuestions} items</span>
        </div>

        <div>
          <span className="text-xs font-mono uppercase tracking-wider text-ink-muted">Incorrect</span>
          <div className="text-3xl font-serif font-medium tabular-nums text-rose-700 dark:text-rose-400 mt-1">
            {incorrectCount}
          </div>
          <span className="text-xs text-ink-secondary">needs review</span>
        </div>

        <div>
          <span className="text-xs font-mono uppercase tracking-wider text-ink-muted">Unanswered</span>
          <div className="text-3xl font-serif font-medium tabular-nums text-accent mt-1">
            {unansweredCount}
          </div>
          <span className="text-xs text-ink-secondary">skipped</span>
        </div>

        <div>
          <span className="text-xs font-mono uppercase tracking-wider text-ink-muted">Time Spent</span>
          <div className="text-3xl font-serif font-medium tabular-nums text-ink mt-1">
            {formatDuration(timeSpentSeconds || 0)}
          </div>
          <span className="text-xs text-ink-secondary">elapsed</span>
        </div>
      </div>

      {/* Domain Performance Breakdown */}
      <section className="space-y-6 pb-8 border-b border-line">
        <div>
          <h2 className="font-serif text-2xl font-medium text-ink">Domain Breakdown</h2>
          <p className="text-sm text-ink-secondary mt-1">
            Vertical tick marks the {PASSING_PERCENTAGE}% target benchmark.
          </p>
        </div>

        <div className="space-y-5">
          {domainStats && domainStats.map(domain => {
            const isPassing = domain.percentage >= PASSING_PERCENTAGE;
            return (
              <div key={domain.name} className="space-y-2">
                <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-1 text-sm">
                  <span className="font-medium text-ink">{domain.name}</span>
                  <div className="flex items-center gap-3 font-mono text-xs tabular-nums">
                    <span className="text-ink-muted">
                      {domain.correct}/{domain.total}
                    </span>
                    <span className={`font-semibold ${
                      isPassing ? 'text-emerald-700 dark:text-emerald-400' : 'text-rose-700 dark:text-rose-400'
                    }`}>
                      {domain.percentage}%
                    </span>
                  </div>
                </div>

                <div className="relative w-full bg-subtle rounded-full h-2 overflow-hidden">
                  <div
                    className={`h-full rounded-full transition-all duration-500 ${
                      isPassing ? 'bg-emerald-600' : 'bg-rose-600'
                    }`}
                    style={{ width: `${domain.percentage}%` }}
                  />
                  <div
                    className="absolute top-0 bottom-0 w-px bg-ink-muted/70"
                    style={{ left: `${PASSING_PERCENTAGE}%` }}
                    title={`${PASSING_PERCENTAGE}% benchmark`}
                  />
                </div>
              </div>
            );
          })}
        </div>
      </section>

      {/* Review Actions */}
      <div className="flex flex-col sm:flex-row items-center justify-between gap-4">
        <div className="flex items-center gap-3 w-full sm:w-auto">
          <button
            type="button"
            onClick={onGoHome}
            className="flex-1 sm:flex-initial px-4 py-2 rounded-lg border border-line hover:bg-subtle text-ink text-sm font-medium flex items-center justify-center gap-2 transition-colors"
          >
            <ArrowLeft className="w-4 h-4 text-ink-secondary" />
            <span>Back to Exams</span>
          </button>

          {onRetake && (
            <button
              type="button"
              onClick={onRetake}
              className="flex-1 sm:flex-initial px-4 py-2 rounded-lg border border-line hover:bg-subtle text-ink text-sm font-medium flex items-center justify-center gap-2 transition-colors"
            >
              <RotateCcw className="w-4 h-4 text-ink-secondary" />
              <span>Retake</span>
            </button>
          )}
        </div>

        <div className="flex flex-col sm:flex-row items-center gap-3 w-full sm:w-auto">
          {incorrectCount > 0 && (
            <button
              type="button"
              onClick={onReviewIncorrect}
              className="w-full sm:w-auto px-4 py-2 rounded-lg border border-rose-600/30 bg-rose-500/8 hover:bg-rose-500/12 text-rose-700 dark:text-rose-400 font-medium text-sm flex items-center justify-center gap-2 transition-colors"
            >
              <Eye className="w-4 h-4" />
              <span>Review Incorrect ({incorrectCount})</span>
            </button>
          )}

          <button
            type="button"
            onClick={onReviewAll}
            className="w-full sm:w-auto px-5 py-2 rounded-lg bg-ink hover:opacity-85 text-canvas font-medium text-sm flex items-center justify-center gap-2 transition-opacity"
          >
            <span>Review All Answers</span>
            <ArrowRight className="w-4 h-4" />
          </button>
        </div>
      </div>

    </div>
  );
}
