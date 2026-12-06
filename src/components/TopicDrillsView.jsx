import React, { useState } from 'react';
import {
  CheckCircle2,
  XCircle,
  ArrowLeft,
  RotateCcw,
  Layers,
  ShieldCheck,
  HardDrive,
  Database,
  Network,
  Key,
  Compass,
  Truck,
  Cloud,
  Check,
  ChevronRight
} from 'lucide-react';
import topicModulesData from '../data/topicDrills.json';
import { shuffleArray } from '../utils/randomizer';

const iconMap = {
  Cloud: Cloud,
  HardDrive: HardDrive,
  Layers: Layers,
  Database: Database,
  Truck: Truck,
  ShieldCheck: ShieldCheck,
  Key: Key,
  Compass: Compass,
  Network: Network
};

export default function TopicDrillsView() {
  const [selectedModule, setSelectedModule] = useState(null);
  const [drillQuestions, setDrillQuestions] = useState([]);
  const [currentIndex, setCurrentIndex] = useState(0);
  const [answersByIndex, setAnswersByIndex] = useState({});
  const [isCompleted, setIsCompleted] = useState(false);

  // Start a drill with a given question count
  const handleStartDrill = (moduleItem, count = 25) => {
    setSelectedModule(moduleItem);
    const shuffled = shuffleArray(moduleItem.questions || []);
    const selected = count === 'all' ? shuffled : shuffled.slice(0, Math.min(count, shuffled.length));
    setDrillQuestions(selected);
    setCurrentIndex(0);
    setAnswersByIndex({});
    setIsCompleted(false);
  };

  const currentQ = drillQuestions[currentIndex];
  const selectedOption = answersByIndex[currentIndex] ?? null;
  const isAnswerRevealed = selectedOption !== null;
  const drillScore = Object.entries(answersByIndex).reduce(
    (acc, [idxStr, chosenOpt]) => {
      const q = drillQuestions[Number(idxStr)];
      if (!q) return acc;
      return {
        correct: acc.correct + (chosenOpt === q.correctAnswer ? 1 : 0),
        total: acc.total + 1
      };
    },
    { correct: 0, total: 0 }
  );

  const handleSelectOption = (optId) => {
    if (isAnswerRevealed || !currentQ) return;
    setAnswersByIndex(prev => ({
      ...prev,
      [currentIndex]: optId
    }));
  };

  const handleNext = () => {
    if (currentIndex < drillQuestions.length - 1) {
      setCurrentIndex(prev => prev + 1);
    } else {
      setIsCompleted(true);
    }
  };

  const handleResetModule = () => {
    setSelectedModule(null);
    setDrillQuestions([]);
    setAnswersByIndex({});
    setIsCompleted(false);
  };

  return (
    <div className="max-w-4xl mx-auto px-6 sm:px-12 py-10 sm:py-16 space-y-10">

      {/* Header */}
      <header className="flex flex-col sm:flex-row sm:items-end justify-between gap-4 pb-6 border-b border-line">
        <div className="space-y-2">
          {selectedModule && (
            <button
              type="button"
              onClick={handleResetModule}
              className="inline-flex items-center gap-1.5 text-xs font-medium text-ink-secondary hover:text-ink transition-colors"
            >
              <ArrowLeft className="w-3.5 h-3.5" />
              <span>All Modules</span>
            </button>
          )}
          <p className="text-xs font-mono uppercase tracking-[0.14em] text-accent">
            Service Micro-Quizzes · 9 Modules
          </p>
          <h1 className="font-serif text-3xl sm:text-4xl font-medium tracking-tight text-ink leading-tight">
            {selectedModule ? selectedModule.title : "Targeted Topic Drills"}
          </h1>
          <p className="text-[15px] text-ink-secondary">
            {selectedModule
              ? selectedModule.description
              : "Focused AWS service drills with immediate rationale after each choice."}
          </p>
        </div>

        {selectedModule && !isCompleted && (
          <span className="text-xs font-mono text-ink-secondary tabular-nums shrink-0">
            Score:{' '}
            <strong className="text-emerald-700 dark:text-emerald-400">{drillScore.correct}</strong>
            <span className="text-ink-muted"> / {drillScore.total}</span>
          </span>
        )}
      </header>

      {/* MODULE SELECTOR LIST (Clean Hairline Rows) */}
      {!selectedModule && (
        <div className="divide-y divide-line border-b border-line">
          {topicModulesData.map(mod => {
            const IconComp = iconMap[mod.icon] || Layers;
            return (
              <div
                key={mod.id}
                className="py-5 flex flex-col sm:flex-row sm:items-center justify-between gap-4"
              >
                <div className="flex items-start gap-3.5 min-w-0">
                  <div className="w-9 h-9 rounded-lg bg-sidebar border border-line flex items-center justify-center text-accent shrink-0 mt-0.5">
                    <IconComp className="w-4 h-4" />
                  </div>
                  <div className="space-y-1 min-w-0">
                    <div className="flex flex-wrap items-baseline gap-2.5">
                      <h2 className="text-base font-medium text-ink">
                        {mod.title}
                      </h2>
                      <span className="text-xs font-mono text-ink-muted tabular-nums">
                        {mod.questionCount} questions
                      </span>
                    </div>
                    <p className="text-sm text-ink-secondary leading-relaxed">
                      {mod.description}
                    </p>
                  </div>
                </div>

                <div className="flex items-center gap-2 shrink-0 pl-12 sm:pl-0">
                  <button
                    type="button"
                    onClick={() => handleStartDrill(mod, 10)}
                    className="px-3 py-1.5 rounded-lg border border-line hover:bg-subtle text-xs font-medium text-ink transition-colors"
                  >
                    10 Qs
                  </button>
                  <button
                    type="button"
                    onClick={() => handleStartDrill(mod, 25)}
                    className="px-3.5 py-1.5 rounded-lg bg-ink hover:opacity-85 text-canvas text-xs font-medium transition-opacity"
                  >
                    25 Qs
                  </button>
                  <button
                    type="button"
                    onClick={() => handleStartDrill(mod, 'all')}
                    className="px-3 py-1.5 rounded-lg border border-line hover:bg-subtle text-xs font-medium text-ink-secondary hover:text-ink transition-colors"
                  >
                    All
                  </button>
                </div>
              </div>
            );
          })}
        </div>
      )}

      {/* ACTIVE DRILL QUESTION VIEW — Open Reading Canvas */}
      {selectedModule && !isCompleted && currentQ && (
        <div className="max-w-3xl space-y-8">

          <div className="space-y-2">
            <div className="flex items-center justify-between text-xs font-mono text-ink-muted tabular-nums">
              <span>Question {currentIndex + 1} of {drillQuestions.length}</span>
              <span>{selectedModule.title}</span>
            </div>
            <div className="w-full bg-subtle rounded-full h-[2px] overflow-hidden">
              <div
                className="bg-accent h-full transition-all duration-300"
                style={{ width: `${((currentIndex + 1) / drillQuestions.length) * 100}%` }}
              />
            </div>
          </div>

          <h2 className="text-lg font-semibold text-ink leading-relaxed">
            {currentQ.question}
          </h2>

          <div className="space-y-3" role="radiogroup" aria-label="Drill answer options">
            {currentQ.options.map(option => {
              const isSelected = selectedOption === option.id;
              const isCorrect = option.id === currentQ.correctAnswer;

              let style = "border-line bg-canvas hover:bg-sidebar hover:border-line-strong text-ink cursor-pointer";
              let badge = "bg-sidebar text-ink-secondary border-line";

              if (isAnswerRevealed) {
                if (isCorrect) {
                  style = "border-emerald-600/60 bg-emerald-500/8 text-ink";
                  badge = "bg-emerald-600 text-white font-semibold border-emerald-600";
                } else if (isSelected && !isCorrect) {
                  style = "border-rose-600/60 bg-rose-500/8 text-ink";
                  badge = "bg-rose-600 text-white font-semibold border-rose-600";
                } else {
                  style = "border-line bg-canvas opacity-60 text-ink-muted";
                }
              }

              return (
                <div
                  key={option.id}
                  role="radio"
                  aria-checked={isSelected}
                  tabIndex={isAnswerRevealed ? -1 : 0}
                  onClick={() => handleSelectOption(option.id)}
                  onKeyDown={(e) => {
                    if (!isAnswerRevealed && (e.key === 'Enter' || e.key === ' ')) {
                      e.preventDefault();
                      handleSelectOption(option.id);
                    }
                  }}
                  className={`flex items-start gap-4 p-4 sm:p-5 rounded-lg border transition-colors focus:outline-none focus:ring-2 focus:ring-accent/40 ${style}`}
                >
                  <div className={`w-7 h-7 rounded-md border flex items-center justify-center text-xs font-mono shrink-0 mt-0.5 ${badge}`}>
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

          {isAnswerRevealed && (
            <div className="pt-6 border-t border-line">
              <div className="border-l-2 border-emerald-600 pl-4 py-1 space-y-1.5">
                <div className="flex items-center gap-2 text-xs font-mono font-medium uppercase tracking-wider text-emerald-700 dark:text-emerald-400">
                  <CheckCircle2 className="w-3.5 h-3.5" />
                  <span>Correct Answer: Option {currentQ.correctAnswer}</span>
                </div>
                <p className="text-[15px] text-ink-secondary leading-relaxed">
                  {currentQ.explanation}
                </p>
              </div>
            </div>
          )}

          <div className="pt-6 border-t border-line flex items-center justify-between gap-4">
            <button
              type="button"
              onClick={() => setCurrentIndex(prev => Math.max(0, prev - 1))}
              disabled={currentIndex === 0}
              className="px-4 py-2 rounded-lg border border-line hover:bg-subtle disabled:opacity-40 disabled:cursor-not-allowed text-sm font-medium text-ink transition-colors"
            >
              Previous
            </button>

            {isAnswerRevealed && (
              <button
                type="button"
                onClick={handleNext}
                className="px-5 py-2 rounded-lg bg-ink hover:opacity-85 text-canvas font-medium text-sm flex items-center gap-1.5 transition-opacity"
              >
                <span>{currentIndex < drillQuestions.length - 1 ? "Next Question" : "View Summary"}</span>
                <ChevronRight className="w-4 h-4" />
              </button>
            )}
          </div>
        </div>
      )}

      {/* DRILL COMPLETED SUMMARY */}
      {isCompleted && (
        <div className="max-w-lg py-8 space-y-6">
          <div className="space-y-2">
            <span className="text-xs font-mono uppercase tracking-wider text-emerald-700 dark:text-emerald-400">
              Completed
            </span>
            <h2 className="font-serif text-3xl font-medium text-ink">
              {drillScore.total > 0 ? Math.round((drillScore.correct / drillScore.total) * 100) : 0}% Accuracy
            </h2>
            <p className="text-sm text-ink-secondary font-mono tabular-nums">
              {drillScore.correct} of {drillScore.total} answered correctly · {selectedModule?.title}
            </p>
          </div>

          <div className="flex flex-wrap items-center gap-3 pt-2">
            <button
              type="button"
              onClick={() => handleStartDrill(selectedModule, drillQuestions.length)}
              className="px-4 py-2 rounded-lg border border-line hover:bg-subtle text-sm font-medium text-ink flex items-center gap-2 transition-colors"
            >
              <RotateCcw className="w-4 h-4" />
              <span>Retry Module</span>
            </button>
            <button
              type="button"
              onClick={handleResetModule}
              className="px-5 py-2 rounded-lg bg-ink hover:opacity-85 text-canvas font-medium text-sm transition-opacity"
            >
              All Modules
            </button>
          </div>
        </div>
      )}

    </div>
  );
}
