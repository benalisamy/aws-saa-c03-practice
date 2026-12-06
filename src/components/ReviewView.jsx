import React, { useState, useEffect } from 'react';
import {
  CheckCircle2,
  XCircle,
  AlertCircle,
  ExternalLink,
  Flag,
  ArrowLeft,
  RotateCcw,
  Check
} from 'lucide-react';

export default function ReviewView({
  result,
  initialFilter = 'all',
  onBackToResults,
  onGoHome,
  onRetake
}) {
  const [filter, setFilter] = useState(initialFilter);

  useEffect(() => {
    setFilter(initialFilter);
  }, [initialFilter]);

  const questionDetails = Array.isArray(result?.questionDetails) ? result.questionDetails : [];

  const filteredQuestions = questionDetails.filter(q => {
    if (filter === 'incorrect') return !q.isCorrect && q.isAnswered;
    if (filter === 'correct') return q.isCorrect;
    if (filter === 'unanswered') return !q.isAnswered;
    if (filter === 'flagged') return !!q.isFlagged;
    return true;
  });

  const incorrectCount = questionDetails.filter(q => !q.isCorrect && q.isAnswered).length;
  const correctCount = questionDetails.filter(q => q.isCorrect).length;
  const unansweredCount = questionDetails.filter(q => !q.isAnswered).length;
  const flaggedCount = questionDetails.filter(q => q.isFlagged).length;

  const filterTabs = [
    { id: 'all', label: 'All', count: questionDetails.length, visible: true },
    { id: 'incorrect', label: 'Incorrect', count: incorrectCount, visible: true },
    { id: 'correct', label: 'Correct', count: correctCount, visible: true },
    { id: 'unanswered', label: 'Unanswered', count: unansweredCount, visible: unansweredCount > 0 },
    { id: 'flagged', label: 'Flagged', count: flaggedCount, visible: flaggedCount > 0 }
  ].filter(t => t.visible);

  return (
    <div className="max-w-4xl mx-auto px-6 sm:px-12 py-10 sm:py-16 space-y-10">

      {/* Header */}
      <header className="flex flex-col sm:flex-row sm:items-end justify-between gap-4">
        <div className="space-y-2">
          <button
            type="button"
            onClick={onBackToResults}
            className="inline-flex items-center gap-1.5 text-xs font-medium text-ink-secondary hover:text-ink transition-colors"
          >
            <ArrowLeft className="w-3.5 h-3.5" />
            <span>Back to Report</span>
          </button>
          <h1 className="font-serif text-3xl sm:text-4xl font-medium tracking-tight text-ink">
            Answer Review
          </h1>
          <p className="text-sm text-ink-secondary">
            Architectural rationales, distractor analysis, and official AWS references.
          </p>
        </div>

        <div className="flex items-center gap-2.5 shrink-0">
          <button
            type="button"
            onClick={onRetake}
            className="px-3.5 py-2 rounded-lg border border-line hover:bg-subtle text-ink text-xs sm:text-sm font-medium flex items-center gap-1.5 transition-colors"
          >
            <RotateCcw className="w-3.5 h-3.5 text-ink-secondary" />
            <span>Retake</span>
          </button>
          <button
            type="button"
            onClick={onGoHome}
            className="px-4 py-2 rounded-lg bg-ink hover:opacity-85 text-canvas text-xs sm:text-sm font-medium transition-opacity"
          >
            Exams
          </button>
        </div>
      </header>

      {/* Underlined Filter Bar */}
      <div className="border-b border-line flex items-center gap-6 overflow-x-auto text-sm">
        {filterTabs.map(tab => {
          const isActive = filter === tab.id;
          return (
            <button
              key={tab.id}
              type="button"
              onClick={() => setFilter(tab.id)}
              className={`pb-3 -mb-px whitespace-nowrap flex items-center gap-2 transition-colors ${
                isActive
                  ? 'border-b-2 border-ink text-ink font-medium'
                  : 'text-ink-secondary hover:text-ink'
              }`}
            >
              <span>{tab.label}</span>
              <span className="font-mono text-xs text-ink-muted tabular-nums">
                {tab.count}
              </span>
            </button>
          );
        })}
      </div>

      {/* Open Hairline-Separated Questions List */}
      <div className="divide-y divide-line">
        {filteredQuestions.map((q, idx) => {
          const userAnswers = q.userAnswers || [];
          const correctAnswers = q.correctAnswers || [];

          return (
            <article key={q.id} className="py-10 first:pt-2 space-y-6">

              {/* Question Meta Row */}
              <div className="flex flex-wrap items-center justify-between gap-3">
                <div className="flex items-center gap-2.5 text-xs font-mono text-ink-muted">
                  <span className="font-medium text-ink">#{idx + 1}</span>
                  <span>·</span>
                  <span>{q.id}</span>
                  <span>·</span>
                  <span className="font-sans text-ink-secondary">{q.domain}</span>
                </div>

                <div className="flex items-center gap-2.5">
                  {q.isFlagged && (
                    <span className="inline-flex items-center gap-1 text-xs font-medium text-accent">
                      <Flag className="w-3 h-3 fill-current" />
                      Flagged
                    </span>
                  )}
                  {q.isCorrect ? (
                    <span className="inline-flex items-center gap-1 text-xs font-medium text-emerald-700 dark:text-emerald-400">
                      <CheckCircle2 className="w-3.5 h-3.5" />
                      Correct
                    </span>
                  ) : q.isAnswered ? (
                    <span className="inline-flex items-center gap-1 text-xs font-medium text-rose-700 dark:text-rose-400">
                      <XCircle className="w-3.5 h-3.5" />
                      Incorrect
                    </span>
                  ) : (
                    <span className="inline-flex items-center gap-1 text-xs font-medium text-accent">
                      <AlertCircle className="w-3.5 h-3.5" />
                      Unanswered
                    </span>
                  )}
                </div>
              </div>

              {/* Title & Service Tags */}
              <div className="space-y-2.5">
                <h2 className="font-serif text-2xl font-medium text-ink tracking-tight">
                  {q.title}
                </h2>
                {q.services && q.services.length > 0 && (
                  <div className="flex flex-wrap items-center gap-1.5">
                    {q.services.map(svc => (
                      <span key={svc} className="px-2.5 py-0.5 rounded-md text-xs bg-sidebar text-ink-secondary border border-line">
                        {svc}
                      </span>
                    ))}
                  </div>
                )}
              </div>

              {/* Scenario & Question */}
              <div className="space-y-3">
                <p className="text-[16px] leading-[1.75] text-ink whitespace-pre-line">
                  {q.scenario}
                </p>
                <p className="text-[16px] font-semibold text-ink pt-1">
                  {q.question}
                </p>
              </div>

              {/* Options */}
              <div className="space-y-2.5">
                {(q.options || []).map(option => {
                  const isUserChoice = userAnswers.includes(option.id);
                  const isCorrectChoice = correctAnswers.includes(option.id);

                  let itemStyle = "border-line bg-canvas text-ink-secondary";
                  let badgeStyle = "bg-sidebar text-ink-muted border-line";

                  if (isCorrectChoice) {
                    itemStyle = "border-emerald-600/60 bg-emerald-500/8 text-ink";
                    badgeStyle = "bg-emerald-600 text-white font-semibold border-emerald-600";
                  } else if (isUserChoice && !isCorrectChoice) {
                    itemStyle = "border-rose-600/60 bg-rose-500/8 text-ink";
                    badgeStyle = "bg-rose-600 text-white font-semibold border-rose-600";
                  }

                  return (
                    <div
                      key={option.id}
                      className={`flex items-start gap-4 p-4 rounded-lg border ${itemStyle}`}
                    >
                      <div className={`w-7 h-7 rounded-md border flex items-center justify-center text-xs font-mono shrink-0 mt-0.5 ${badgeStyle}`}>
                        {isCorrectChoice ? (
                          <Check className="w-4 h-4 stroke-[2.5]" />
                        ) : isUserChoice ? (
                          <XCircle className="w-4 h-4 stroke-[2.5]" />
                        ) : (
                          option.id
                        )}
                      </div>

                      <div className="flex-1 text-[15px] leading-relaxed">
                        {(isUserChoice || isCorrectChoice) && (
                          <div className="flex items-center gap-2 mb-1">
                            {isUserChoice && (
                              <span className="text-[11px] font-mono text-ink-muted">
                                Your selection
                              </span>
                            )}
                            {isUserChoice && isCorrectChoice && <span className="text-ink-muted">·</span>}
                            {isCorrectChoice && (
                              <span className="text-[11px] font-mono text-emerald-700 dark:text-emerald-400 font-medium">
                                Correct answer
                              </span>
                            )}
                          </div>
                        )}
                        <div>{option.text}</div>
                      </div>
                    </div>
                  );
                })}
              </div>

              {/* Explanation */}
              {q.explanation && (
                <div className="pt-4 space-y-5">
                  <div className="bg-sidebar border border-line rounded-lg p-5 text-[15px] text-ink-secondary leading-relaxed">
                    <span className="font-semibold text-ink block mb-1">Summary</span>
                    {q.explanation.summary}
                  </div>

                  <div className="border-l-2 border-emerald-600 pl-4 py-1 space-y-1.5">
                    <h3 className="text-xs font-mono font-medium text-emerald-700 dark:text-emerald-400 uppercase tracking-wider">
                      Why the correct option works
                    </h3>
                    <p className="text-[15px] text-ink leading-relaxed">
                      {q.explanation.correctReason}
                    </p>
                  </div>

                  {q.explanation.incorrectReasons && (
                    <div className="divide-y divide-line border-y border-line">
                      {Object.entries(q.explanation.incorrectReasons)
                        .sort(([a], [b]) => a.localeCompare(b))
                        .map(([optId, reason]) => (
                        <div key={optId} className="py-3 text-sm text-ink-secondary leading-relaxed">
                          <span className="font-mono font-semibold text-rose-700 dark:text-rose-400 mr-2">
                            Option {optId}:
                          </span>
                          {reason}
                        </div>
                      ))}
                    </div>
                  )}

                  {q.explanation.cheatSheet && (
                    <div className="border-l-2 border-accent pl-4 py-1 space-y-1.5">
                      <h3 className="text-xs font-mono font-medium text-accent uppercase tracking-wider">
                        Key Takeaways
                      </h3>
                      <ul className="list-disc list-inside space-y-1 text-sm text-ink-secondary">
                        {q.explanation.cheatSheet.map((tip, tIdx) => (
                          <li key={tIdx} className="leading-relaxed">{tip}</li>
                        ))}
                      </ul>
                    </div>
                  )}

                  {q.explanation.awsDocLink && (
                    <div>
                      <a
                        href={q.explanation.awsDocLink}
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

            </article>
          );
        })}
      </div>

    </div>
  );
}
