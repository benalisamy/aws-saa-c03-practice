import React, { useEffect, useRef } from 'react';
import { Flag, X } from 'lucide-react';

export default function QuestionPalette({
  questions,
  currentIndex,
  onSelectIndex,
  userAnswers,
  flaggedQuestions,
  isOpen,
  onClose
}) {
  const modalRef = useRef(null);
  const previousFocusRef = useRef(null);

  useEffect(() => {
    if (!isOpen) return;

    previousFocusRef.current = document.activeElement;

    const handleKeyDown = (e) => {
      if (e.key === 'Escape') {
        onClose();
        return;
      }

      if (e.key === 'Tab' && modalRef.current) {
        const focusable = modalRef.current.querySelectorAll(
          'button:not([disabled]), [href], input:not([disabled]), select:not([disabled]), textarea:not([disabled]), [tabindex]:not([tabindex="-1"])'
        );
        if (focusable.length === 0) return;
        const first = focusable[0];
        const last = focusable[focusable.length - 1];

        if (e.shiftKey && document.activeElement === first) {
          e.preventDefault();
          last.focus();
        } else if (!e.shiftKey && document.activeElement === last) {
          e.preventDefault();
          first.focus();
        }
      }
    };
    window.addEventListener('keydown', handleKeyDown);

    const focusable = modalRef.current?.querySelectorAll('button:not([disabled])');
    if (focusable && focusable.length > 0) {
      focusable[0].focus();
    }

    return () => {
      window.removeEventListener('keydown', handleKeyDown);
      if (previousFocusRef.current && typeof previousFocusRef.current.focus === 'function') {
        previousFocusRef.current.focus();
      }
    };
  }, [isOpen, onClose]);

  if (!isOpen) return null;

  const answeredCount = Object.keys(userAnswers).filter(k => (userAnswers[k] || []).length > 0).length;
  const flaggedCount = Object.keys(flaggedQuestions).filter(k => flaggedQuestions[k]).length;
  const unansweredCount = questions.length - answeredCount;

  return (
    <div
      className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-black/40 backdrop-blur-xs"
      role="dialog"
      aria-modal="true"
      aria-labelledby="question-palette-title"
    >
      <div
        ref={modalRef}
        className="bg-canvas border border-line rounded-xl w-full max-w-2xl max-h-[85vh] flex flex-col shadow-xl"
      >

        {/* Header */}
        <div className="px-6 py-4 border-b border-line flex items-center justify-between">
          <div>
            <h3 id="question-palette-title" className="font-serif text-lg font-medium text-ink">
              Question Navigator
            </h3>
            <p className="text-xs text-ink-muted mt-0.5">Select any item to jump directly</p>
          </div>
          <button
            type="button"
            onClick={onClose}
            className="p-1.5 rounded-lg text-ink-secondary hover:text-ink hover:bg-subtle transition-colors"
            aria-label="Close question palette"
          >
            <X className="w-5 h-5" />
          </button>
        </div>

        {/* Legend */}
        <div className="px-6 py-3 bg-sidebar border-b border-line flex flex-wrap items-center gap-5 text-xs text-ink-secondary">
          <div className="flex items-center gap-2">
            <span className="w-3 h-3 rounded bg-ink" />
            <span className="tabular-nums">Answered ({answeredCount})</span>
          </div>
          <div className="flex items-center gap-2">
            <span className="w-3 h-3 rounded bg-canvas border border-line-strong" />
            <span className="tabular-nums">Unanswered ({unansweredCount})</span>
          </div>
          <div className="flex items-center gap-2">
            <span className="w-3.5 h-3.5 rounded bg-accent/15 border border-accent/50 text-accent flex items-center justify-center">
              <Flag className="w-2 h-2 fill-current" />
            </span>
            <span className="tabular-nums">Flagged ({flaggedCount})</span>
          </div>
        </div>

        {/* Questions Grid */}
        <div className="p-6 overflow-y-auto max-h-[52vh]">
          <div className="grid grid-cols-5 sm:grid-cols-8 md:grid-cols-10 gap-2.5">
            {questions.map((q, idx) => {
              const isAnswered = (userAnswers[q.id] || []).length > 0;
              const isFlagged = flaggedQuestions[q.id];
              const isCurrent = currentIndex === idx;

              let btnStyle = "bg-canvas text-ink-secondary border-line hover:border-line-strong hover:text-ink";
              if (isAnswered) {
                btnStyle = "bg-ink text-canvas border-ink font-medium";
              }
              if (isCurrent) {
                btnStyle += " ring-2 ring-accent ring-offset-2 ring-offset-canvas";
              }

              return (
                <button
                  key={q.id}
                  type="button"
                  onClick={() => {
                    onSelectIndex(idx);
                    onClose();
                  }}
                  className={`relative h-10 rounded-lg border text-xs font-mono tabular-nums flex items-center justify-center transition-colors ${btnStyle}`}
                  aria-label={`Question ${idx + 1}: ${isAnswered ? 'Answered' : 'Unanswered'}${isFlagged ? ', Flagged' : ''}${isCurrent ? ', Current' : ''}`}
                >
                  {idx + 1}
                  {isFlagged && (
                    <span className="absolute -top-1 -right-1 w-3.5 h-3.5 rounded-full bg-accent text-accent-fg flex items-center justify-center">
                      <Flag className="w-2 h-2 fill-current" />
                    </span>
                  )}
                </button>
              );
            })}
          </div>
        </div>

        {/* Footer */}
        <div className="px-6 py-3.5 border-t border-line bg-sidebar flex justify-end">
          <button
            type="button"
            onClick={onClose}
            className="px-4 py-1.5 rounded-lg bg-canvas hover:bg-subtle border border-line text-xs font-medium text-ink transition-colors"
          >
            Close
          </button>
        </div>

      </div>
    </div>
  );
}
