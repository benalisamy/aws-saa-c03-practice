import React, { useState, useEffect } from 'react';
import {
  Play,
  AlertCircle,
  RotateCcw
} from 'lucide-react';
import { PASSING_SCORE } from '../utils/scoring';

export default function HomeView({
  onStartQuiz,
  examHistory = [],
  onReviewPastAttempt,
  activeSession,
  onResumeActiveSession,
  onDiscardActiveSession,
  allQuestions = [],
  isBankLoading = false,
  bankLoadError = null,
  onRetryLoadBank,
  randomSettings,
  onToggleRandomSetting
}) {
  const [homeTab, setHomeTab] = useState('exams'); // 'exams' | 'custom' | 'history'
  const [selectedDomain, setSelectedDomain] = useState('all');
  const [selectedService, setSelectedService] = useState('all');
  const [now, setNow] = useState(() => Date.now());

  useEffect(() => {
    if (
      activeSession?.mode !== 'timed' ||
      !activeSession?.deadlineAt ||
      activeSession.deadlineAt <= Date.now()
    ) {
      return;
    }
    const interval = setInterval(() => {
      setNow(Date.now());
    }, 5000);
    return () => clearInterval(interval);
  }, [activeSession?.mode, activeSession?.deadlineAt]);

  const isBankReady = !isBankLoading && !bankLoadError && Array.isArray(allQuestions) && allQuestions.length > 0;
  const isSessionExpired = Boolean(
    activeSession?.mode === 'timed' &&
    activeSession?.deadlineAt &&
    activeSession.deadlineAt <= now
  );
  const activeAnsweredCount = activeSession
    ? Object.keys(activeSession.userAnswers || {}).filter(k => (activeSession.userAnswers[k] || []).length > 0).length
    : 0;
  const isShuffleQuestions = randomSettings?.shuffleQuestions !== false;
  const isShuffleOptions = randomSettings?.shuffleOptions !== false;

  const domains = [
    "Domain 1: Design Secure Architectures",
    "Domain 2: Design Resilient Architectures",
    "Domain 3: Design High-Performing Architectures",
    "Domain 4: Design Cost-Optimized Architectures"
  ];

  const uniqueServices = Array.from(
    new Set((allQuestions || []).flatMap(q => q.services || []))
  ).sort();

  const getSetQuestions = (setName) => {
    return (allQuestions || []).filter(q => q.examSet === setName);
  };

  // Helper for Final Test: 1 question per concept (65 distinct concepts, 0 concept duplicates)
  const handleStartFinalTest = (mode = 'timed') => {
    if (!isBankReady) return;

    const byConcept = new Map();
    allQuestions.forEach(q => {
      const cId = q.conceptId || q.id;
      if (!byConcept.has(cId)) byConcept.set(cId, []);
      byConcept.get(cId).push(q);
    });

    const sample = [];
    byConcept.forEach(variants => {
      const picked = variants[Math.floor(Math.random() * variants.length)];
      sample.push(picked);
    });

    for (let i = sample.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      [sample[i], sample[j]] = [sample[j], sample[i]];
    }

    onStartQuiz({
      mode,
      questions: sample.slice(0, 65),
      timeLimitMinutes: mode === 'timed' ? 130 : null,
      examTitle: "Final Simulation (65 Unique Concepts)",
      examSet: null,
      isFinalTest: true
    });
  };

  const filteredDrillQuestions = (allQuestions || []).filter(q => {
    if (selectedDomain !== 'all' && q.domain !== selectedDomain) return false;
    if (selectedService !== 'all' && !q.services?.includes(selectedService)) return false;
    return true;
  });

  const examSets = [
    {
      id: "set-1",
      code: "01",
      title: "Enterprise Architecture",
      desc: "Weighted mix across Security, Resiliency, High Performance, and Cost Optimization."
    },
    {
      id: "set-2",
      code: "02",
      title: "High Availability & Scaling",
      desc: "Multi-AZ failover, Auto Scaling lifecycle hooks, serverless event routing, and decoupling."
    },
    {
      id: "set-3",
      code: "03",
      title: "Security & Compliance",
      desc: "IAM permission boundaries, KMS key policies, VPC endpoints, and multi-account governance."
    },
    {
      id: "set-4",
      code: "04",
      title: "Global Performance & DR",
      desc: "Cross-region replication, data lake partitioning, hybrid DNS routing, and compute pricing."
    }
  ];

  return (
    <div className="max-w-4xl mx-auto px-6 sm:px-12 py-10 sm:py-16 space-y-10">

      {/* Inline Status Alerts (only shown when relevant) */}
      {(isBankLoading || bankLoadError || activeSession) && (
        <div className="space-y-3">
          {isBankLoading && (
            <div className="py-2.5 px-4 rounded-lg bg-sidebar border border-line flex items-center gap-3 text-sm text-ink-secondary">
              <div className="w-4 h-4 border-2 border-accent border-t-transparent rounded-full animate-spin shrink-0" />
              <span>Loading 260-question SAA-C03 bank and checking saved session...</span>
            </div>
          )}

          {bankLoadError && (
            <div className="p-4 rounded-lg bg-rose-500/8 border border-rose-500/30 flex flex-col sm:flex-row sm:items-center justify-between gap-4">
              <div className="flex items-start gap-3">
                <AlertCircle className="w-5 h-5 text-rose-600 dark:text-rose-400 shrink-0 mt-0.5" />
                <div>
                  <h3 className="text-sm font-medium text-ink">Failed to load practice question bank</h3>
                  <p className="text-sm text-ink-secondary mt-0.5">{bankLoadError}</p>
                </div>
              </div>
              {onRetryLoadBank && (
                <button
                  type="button"
                  onClick={onRetryLoadBank}
                  className="px-4 py-2 rounded-lg bg-rose-600 hover:bg-rose-500 text-white font-medium text-sm flex items-center gap-2 shrink-0 transition-colors"
                >
                  <RotateCcw className="w-4 h-4" />
                  <span>Retry</span>
                </button>
              )}
            </div>
          )}

          {activeSession && (
            <div className="p-4 rounded-lg bg-sidebar border border-line border-l-2 border-l-accent flex flex-col sm:flex-row sm:items-center justify-between gap-4">
              <div>
                <p className="text-sm font-medium text-ink">
                  {isSessionExpired ? 'Expired timed session ready to grade' : 'Exam session in progress'}
                </p>
                <p className="text-xs text-ink-secondary mt-0.5">
                  {activeSession.examTitle ? `${activeSession.examTitle} · ` : ''}
                  <span className="capitalize">{activeSession.mode}</span> ·{' '}
                  <span className="font-mono tabular-nums text-ink">{activeAnsweredCount}/{activeSession.questions?.length}</span> answered
                  {isSessionExpired && ' · Time elapsed'}
                </p>
              </div>
              <div className="flex items-center gap-2.5 shrink-0">
                <button
                  type="button"
                  onClick={onDiscardActiveSession}
                  className="px-3 py-1.5 text-xs font-medium text-ink-secondary hover:text-rose-600 dark:hover:text-rose-400 transition-colors"
                >
                  Discard
                </button>
                <button
                  type="button"
                  onClick={onResumeActiveSession}
                  className="px-3.5 py-1.5 rounded-lg bg-ink hover:opacity-85 text-canvas text-xs font-medium flex items-center gap-1.5 transition-opacity"
                >
                  <Play className="w-3 h-3 fill-current" />
                  <span>{isSessionExpired ? 'Finalize Results' : 'Resume'}</span>
                </button>
              </div>
            </div>
          )}
        </div>
      )}

      {/* Editorial Header */}
      <header className="space-y-3">
        <p className="text-xs font-mono uppercase tracking-[0.14em] text-accent">
          AWS Certified Solutions Architect — Associate
        </p>
        <h1 className="font-serif text-4xl sm:text-[42px] font-medium tracking-tight text-ink leading-[1.12]">
          Practice Exams
        </h1>
        <p className="text-[15.5px] text-ink-secondary max-w-2xl leading-relaxed">
          260 scenario-based questions across 65 concepts, calibrated to official domain weightings and a {PASSING_SCORE}/1000 target.
        </p>
      </header>

      {/* Single-Screen Tab Bar */}
      <div className="border-b border-line flex items-center gap-7 text-sm">
        <button
          type="button"
          onClick={() => setHomeTab('exams')}
          className={`pb-3 -mb-px transition-colors ${
            homeTab === 'exams'
              ? 'border-b-2 border-ink text-ink font-medium'
              : 'text-ink-secondary hover:text-ink'
          }`}
        >
          Full Exams
        </button>

        <button
          type="button"
          onClick={() => setHomeTab('custom')}
          className={`pb-3 -mb-px transition-colors ${
            homeTab === 'custom'
              ? 'border-b-2 border-ink text-ink font-medium'
              : 'text-ink-secondary hover:text-ink'
          }`}
        >
          Custom Practice
        </button>

        <button
          type="button"
          onClick={() => setHomeTab('history')}
          className={`pb-3 -mb-px transition-colors flex items-center gap-2 ${
            homeTab === 'history'
              ? 'border-b-2 border-ink text-ink font-medium'
              : 'text-ink-secondary hover:text-ink'
          }`}
        >
          <span>History</span>
          <span className="font-mono text-xs text-ink-muted tabular-nums">
            {examHistory.length}
          </span>
        </button>
      </div>

      {/* TAB 1: FULL EXAMS — Open Hairline List */}
      {homeTab === 'exams' && (
        <div>
          <div className="divide-y divide-line border-b border-line">
            {examSets.map((set) => {
              const setQs = getSetQuestions(set.id);
              const setDisabled = !isBankReady || setQs.length === 0;
              return (
                <div
                  key={set.id}
                  className="py-5 flex flex-col sm:flex-row sm:items-center justify-between gap-4"
                >
                  <div className="flex items-start gap-4 min-w-0">
                    <span className="font-mono text-xs text-ink-muted tabular-nums pt-1 shrink-0">
                      {set.code}
                    </span>
                    <div className="space-y-1 min-w-0">
                      <div className="flex flex-wrap items-baseline gap-2.5">
                        <h2 className="text-base font-medium text-ink">
                          {set.title}
                        </h2>
                        <span className="text-xs font-mono text-ink-muted tabular-nums">
                          {isBankLoading ? '…' : setQs.length} Qs · 130 min
                        </span>
                      </div>
                      <p className="text-sm text-ink-secondary leading-relaxed">
                        {set.desc}
                      </p>
                    </div>
                  </div>

                  <div className="flex items-center gap-2.5 sm:shrink-0 pl-7 sm:pl-0">
                    <button
                      type="button"
                      disabled={setDisabled}
                      onClick={() => onStartQuiz({
                        mode: 'review',
                        questions: setQs,
                        timeLimitMinutes: null,
                        examTitle: `Set ${set.code} — ${set.title} (Review)`,
                        examSet: set.id
                      })}
                      className="px-3.5 py-2 rounded-lg border border-line hover:bg-subtle disabled:opacity-40 disabled:cursor-not-allowed text-ink text-xs sm:text-sm font-medium transition-colors"
                    >
                      Review
                    </button>

                    <button
                      type="button"
                      disabled={setDisabled}
                      onClick={() => onStartQuiz({
                        mode: 'timed',
                        questions: setQs,
                        timeLimitMinutes: 130,
                        examTitle: `Set ${set.code} — ${set.title} (Timed)`,
                        examSet: set.id
                      })}
                      className="px-4 py-2 rounded-lg bg-ink hover:opacity-85 disabled:opacity-40 disabled:cursor-not-allowed text-canvas text-xs sm:text-sm font-medium transition-opacity"
                    >
                      Timed Exam
                    </button>
                  </div>
                </div>
              );
            })}

            {/* Final 65-Concept Simulation Row */}
            <div className="py-5 flex flex-col sm:flex-row sm:items-center justify-between gap-4">
              <div className="flex items-start gap-4 min-w-0">
                <span className="font-mono text-xs text-accent font-medium pt-1 shrink-0">
                  MIX
                </span>
                <div className="space-y-1 min-w-0">
                  <div className="flex flex-wrap items-baseline gap-2.5">
                    <h2 className="text-base font-medium text-ink">
                      Final Simulation — 65 Unique Concepts
                    </h2>
                    <span className="text-xs font-mono text-ink-muted tabular-nums">
                      65 Qs · 130 min
                    </span>
                  </div>
                  <p className="text-sm text-ink-secondary leading-relaxed">
                    Draws one random scenario variant from every architecture concept with zero repeats.
                  </p>
                </div>
              </div>

              <div className="flex items-center gap-2.5 sm:shrink-0 pl-9 sm:pl-0">
                <button
                  type="button"
                  disabled={!isBankReady}
                  onClick={() => handleStartFinalTest('review')}
                  className="px-3.5 py-2 rounded-lg border border-line hover:bg-subtle disabled:opacity-40 disabled:cursor-not-allowed text-ink text-xs sm:text-sm font-medium transition-colors"
                >
                  Review
                </button>
                <button
                  type="button"
                  disabled={!isBankReady}
                  onClick={() => handleStartFinalTest('timed')}
                  className="px-4 py-2 rounded-lg bg-ink hover:opacity-85 disabled:opacity-40 disabled:cursor-not-allowed text-canvas text-xs sm:text-sm font-medium transition-opacity"
                >
                  Timed Exam
                </button>
              </div>
            </div>
          </div>

          {/* Quiet Inline Randomizer Switches */}
          <div className="pt-5 flex flex-wrap items-center justify-between gap-4 text-xs text-ink-secondary">
            <span className="font-mono text-ink-muted">
              Anti-memorization shuffling
            </span>
            <div className="flex flex-wrap items-center gap-4">
              <button
                type="button"
                onClick={() => onToggleRandomSetting && onToggleRandomSetting('shuffleQuestions')}
                className="inline-flex items-center gap-2 hover:text-ink transition-colors"
              >
                <span className={`w-2 h-2 rounded-full ${isShuffleQuestions ? 'bg-accent' : 'bg-line-strong'}`} />
                <span>Shuffle questions: <strong className="font-medium text-ink">{isShuffleQuestions ? 'On' : 'Off'}</strong></span>
              </button>

              <button
                type="button"
                onClick={() => onToggleRandomSetting && onToggleRandomSetting('shuffleOptions')}
                className="inline-flex items-center gap-2 hover:text-ink transition-colors"
              >
                <span className={`w-2 h-2 rounded-full ${isShuffleOptions ? 'bg-accent' : 'bg-line-strong'}`} />
                <span>Shuffle options (A–D): <strong className="font-medium text-ink">{isShuffleOptions ? 'On' : 'Off'}</strong></span>
              </button>
            </div>
          </div>
        </div>
      )}

      {/* TAB 2: CUSTOM PRACTICE */}
      {homeTab === 'custom' && (
        <div className="space-y-8 max-w-2xl">
          <p className="text-sm text-ink-secondary leading-relaxed">
            Assemble a focused practice set filtered by an official SAA-C03 domain or AWS service tag.
          </p>

          <div className="grid grid-cols-1 sm:grid-cols-2 gap-5">
            <div className="space-y-2">
              <label htmlFor="domain-filter-select" className="block text-xs font-medium text-ink-secondary">
                Exam Domain
              </label>
              <select
                id="domain-filter-select"
                value={selectedDomain}
                onChange={(e) => {
                  setSelectedDomain(e.target.value);
                  setSelectedService('all');
                }}
                className="w-full bg-canvas border border-line rounded-lg px-3.5 py-2.5 text-sm text-ink focus:outline-none focus:border-ink transition-colors"
              >
                <option value="all">All Domains (Full Coverage)</option>
                {domains.map(dom => (
                  <option key={dom} value={dom}>{dom}</option>
                ))}
              </select>
            </div>

            <div className="space-y-2">
              <label htmlFor="service-filter-select" className="block text-xs font-medium text-ink-secondary">
                AWS Service Tag
              </label>
              <select
                id="service-filter-select"
                value={selectedService}
                onChange={(e) => {
                  setSelectedService(e.target.value);
                  setSelectedDomain('all');
                }}
                className="w-full bg-canvas border border-line rounded-lg px-3.5 py-2.5 text-sm text-ink focus:outline-none focus:border-ink transition-colors"
              >
                <option value="all">All Services</option>
                {uniqueServices.map(svc => (
                  <option key={svc} value={svc}>{svc}</option>
                ))}
              </select>
            </div>
          </div>

          <div className="pt-6 border-t border-line flex flex-col sm:flex-row sm:items-center justify-between gap-4">
            <div className="text-sm text-ink-secondary">
              Matching questions:{' '}
              <span className="font-mono font-medium text-ink tabular-nums">
                {isBankLoading ? '…' : filteredDrillQuestions.length}
              </span>
            </div>

            <div className="flex items-center gap-3">
              <button
                type="button"
                disabled={!isBankReady || filteredDrillQuestions.length === 0}
                onClick={() => {
                  onStartQuiz({
                    mode: 'review',
                    questions: filteredDrillQuestions,
                    timeLimitMinutes: null,
                    examTitle: "Custom Domain/Service Review"
                  });
                }}
                className="px-4 py-2 rounded-lg border border-line hover:bg-subtle disabled:opacity-40 disabled:cursor-not-allowed text-ink text-sm font-medium transition-colors"
              >
                Start Review
              </button>

              <button
                type="button"
                disabled={!isBankReady || filteredDrillQuestions.length === 0}
                onClick={() => {
                  onStartQuiz({
                    mode: 'timed',
                    questions: filteredDrillQuestions,
                    timeLimitMinutes: Math.max(10, Math.round(filteredDrillQuestions.length * 2)),
                    examTitle: "Custom Domain/Service Timed"
                  });
                }}
                className="px-4 py-2 rounded-lg bg-ink hover:opacity-85 disabled:opacity-40 disabled:cursor-not-allowed text-canvas text-sm font-medium transition-opacity"
              >
                Start Timed
              </button>
            </div>
          </div>
        </div>
      )}

      {/* TAB 3: HISTORY */}
      {homeTab === 'history' && (
        <div>
          {examHistory.length === 0 ? (
            <div className="py-12 border-b border-line text-sm text-ink-secondary">
              No completed attempts yet. Start a timed or review exam to track your progress toward {PASSING_SCORE}/1000.
            </div>
          ) : (
            <div className="overflow-x-auto border-b border-line">
              <table className="w-full text-left text-sm">
                <thead className="text-ink-muted font-mono uppercase text-[11px] tracking-wider border-b border-line">
                  <tr>
                    <th className="py-3 pr-4 font-medium">Date</th>
                    <th className="py-3 px-4 font-medium">Exam</th>
                    <th className="py-3 px-4 font-medium">Score</th>
                    <th className="py-3 px-4 font-medium">Accuracy</th>
                    <th className="py-3 px-4 font-medium">Benchmark</th>
                    <th className="py-3 pl-4 text-right font-medium">Action</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-line">
                  {examHistory.slice(0, 15).map((attempt) => (
                    <tr key={attempt.id} className="hover:bg-sidebar/70 transition-colors">
                      <td className="py-4 pr-4 text-ink-secondary whitespace-nowrap text-xs font-mono tabular-nums">
                        {new Date(attempt.date).toLocaleDateString()} {new Date(attempt.date).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })}
                      </td>
                      <td className="py-4 px-4 text-ink">
                        <div className="font-medium text-sm">{attempt.examTitle || 'Practice Exam'}</div>
                        <div className="text-xs capitalize text-ink-muted">{attempt.mode}</div>
                      </td>
                      <td className="py-4 px-4 font-mono font-medium text-ink tabular-nums">
                        {attempt.scaledScore} <span className="text-ink-muted text-xs">/ 1000</span>
                      </td>
                      <td className="py-4 px-4 font-mono text-xs text-ink-secondary tabular-nums">
                        {attempt.percentage}% ({attempt.correctCount}/{attempt.totalQuestions})
                      </td>
                      <td className="py-4 px-4">
                        {attempt.passed ? (
                          <span className="text-xs font-medium text-emerald-700 dark:text-emerald-400">
                            Target Met
                          </span>
                        ) : (
                          <span className="text-xs font-medium text-rose-700 dark:text-rose-400">
                            Below {PASSING_SCORE}
                          </span>
                        )}
                      </td>
                      <td className="py-4 pl-4 text-right">
                        <button
                          type="button"
                          onClick={() => onReviewPastAttempt(attempt)}
                          className="px-3 py-1.5 rounded-lg border border-line hover:bg-subtle text-ink text-xs font-medium transition-colors"
                        >
                          Review
                        </button>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          )}
        </div>
      )}

    </div>
  );
}
