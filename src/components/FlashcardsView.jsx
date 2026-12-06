import React, { useState, useEffect, useRef, useCallback } from 'react';
import {
  ChevronLeft,
  ChevronRight,
  RotateCw,
  Shuffle,
  Lightbulb
} from 'lucide-react';
import flashcardsData from '../data/flashcards.json';
import { shuffleArray } from '../utils/randomizer';

export default function FlashcardsView() {
  const [selectedCategory, setSelectedCategory] = useState('All');
  const [currentIndex, setCurrentIndex] = useState(0);
  const [isFlipped, setIsFlipped] = useState(false);
  const [cards, setCards] = useState(flashcardsData);
  const flipTimerRef = useRef(null);

  const categories = ['All', ...Array.from(new Set(flashcardsData.map(c => c.category)))];

  const filteredCards = selectedCategory === 'All'
    ? cards
    : cards.filter(c => c.category === selectedCategory);

  const currentCard = filteredCards[currentIndex] || filteredCards[0];

  useEffect(() => {
    return () => {
      if (flipTimerRef.current) {
        clearTimeout(flipTimerRef.current);
      }
    };
  }, []);

  const handleNext = useCallback(() => {
    if (filteredCards.length === 0) return;
    setIsFlipped(false);
    if (flipTimerRef.current) clearTimeout(flipTimerRef.current);
    flipTimerRef.current = setTimeout(() => {
      setCurrentIndex(prev => (prev + 1) % filteredCards.length);
    }, 150);
  }, [filteredCards.length]);

  const handlePrev = useCallback(() => {
    if (filteredCards.length === 0) return;
    setIsFlipped(false);
    if (flipTimerRef.current) clearTimeout(flipTimerRef.current);
    flipTimerRef.current = setTimeout(() => {
      setCurrentIndex(prev => (prev - 1 + filteredCards.length) % filteredCards.length);
    }, 150);
  }, [filteredCards.length]);

  const handleShuffle = () => {
    setIsFlipped(false);
    setCards(shuffleArray(cards));
    setCurrentIndex(0);
  };

  // Keyboard navigation
  useEffect(() => {
    const handleKeyDown = (e) => {
      if (e.ctrlKey || e.metaKey || e.altKey) return;
      if (e.target.tagName === 'BUTTON' || e.target.tagName === 'INPUT') return;
      if (e.code === 'Space') {
        e.preventDefault();
        setIsFlipped(prev => !prev);
      } else if (e.code === 'ArrowRight') {
        handleNext();
      } else if (e.code === 'ArrowLeft') {
        handlePrev();
      }
    };
    window.addEventListener('keydown', handleKeyDown);
    return () => window.removeEventListener('keydown', handleKeyDown);
  }, [handleNext, handlePrev]);

  return (
    <div className="max-w-4xl mx-auto px-6 sm:px-12 py-10 sm:py-16 space-y-10">

      {/* Header */}
      <header className="flex flex-col sm:flex-row sm:items-end justify-between gap-4">
        <div className="space-y-2">
          <p className="text-xs font-mono uppercase tracking-[0.14em] text-accent">
            Active Recall · {flashcardsData.length} Cards
          </p>
          <h1 className="font-serif text-4xl font-medium tracking-tight text-ink leading-tight">
            Architecture Flashcards
          </h1>
          <p className="text-[15px] text-ink-secondary">
            Concise service comparisons and exam rules. Press Space to flip.
          </p>
        </div>

        <button
          type="button"
          onClick={handleShuffle}
          className="px-4 py-2 rounded-lg border border-line hover:bg-subtle text-ink text-xs sm:text-sm font-medium flex items-center gap-2 transition-colors self-start sm:self-auto"
        >
          <Shuffle className="w-4 h-4 text-accent" />
          <span>Shuffle Deck</span>
        </button>
      </header>

      {/* Underlined Category Filter */}
      <div className="border-b border-line flex items-center gap-6 overflow-x-auto text-sm">
        {categories.map(cat => (
          <button
            key={cat}
            type="button"
            onClick={() => {
              setSelectedCategory(cat);
              setCurrentIndex(0);
              setIsFlipped(false);
            }}
            className={`pb-3 -mb-px whitespace-nowrap transition-colors ${
              selectedCategory === cat
                ? 'border-b-2 border-ink text-ink font-medium'
                : 'text-ink-secondary hover:text-ink'
            }`}
          >
            {cat}
          </button>
        ))}
      </div>

      {/* Tactile Index Card */}
      {currentCard && (
        <div className="flex flex-col items-center space-y-6">

          <div
            role="button"
            tabIndex={0}
            aria-label={isFlipped ? 'Flashcard answer view. Press Enter or Space to flip to question.' : 'Flashcard question view. Press Enter or Space to reveal answer.'}
            onClick={() => setIsFlipped(prev => !prev)}
            onKeyDown={(e) => {
              if (e.key === 'Enter' || e.key === ' ') {
                e.preventDefault();
                setIsFlipped(prev => !prev);
              }
            }}
            className="w-full min-h-[380px] sm:min-h-[420px] rounded-xl bg-canvas border border-line hover:border-line-strong shadow-[0_2px_16px_rgba(0,0,0,0.04)] focus:outline-none focus:ring-2 focus:ring-accent/40 p-8 sm:p-14 cursor-pointer transition-all flex flex-col justify-between select-none"
          >
            {/* Card Header */}
            <div className="flex items-center justify-between gap-3 text-xs">
              <div className="flex flex-wrap items-center gap-2">
                <span className="font-mono uppercase tracking-wider text-accent font-medium">
                  {currentCard.category}
                </span>
                <span className="text-ink-muted">·</span>
                <span className="text-ink-secondary font-medium">
                  {currentCard.topic}
                </span>
              </div>

              <div className="text-ink-muted font-mono tabular-nums shrink-0">
                {currentIndex + 1} / {filteredCards.length}
              </div>
            </div>

            {/* Card Body */}
            <div className="py-8">
              {!isFlipped ? (
                <p className="font-serif text-2xl sm:text-[28px] font-medium text-ink leading-snug">
                  {currentCard.front}
                </p>
              ) : (
                <div className="space-y-6">
                  <div className="text-[16px] text-ink leading-[1.75] whitespace-pre-line font-normal">
                    {currentCard.back}
                  </div>

                  {currentCard.keyTip && (
                    <div className="border-l-2 border-accent pl-4 py-1 flex items-start gap-2.5 text-sm text-ink-secondary bg-sidebar rounded-r-lg p-3.5">
                      <Lightbulb className="w-4 h-4 shrink-0 text-accent mt-0.5" />
                      <div>
                        <span className="font-semibold text-ink block mb-0.5">Key Takeaway</span>
                        {currentCard.keyTip}
                      </div>
                    </div>
                  )}
                </div>
              )}
            </div>

            {/* Card Footer */}
            <div className="flex items-center justify-between pt-4 border-t border-line text-xs text-ink-muted font-mono">
              <span className="flex items-center gap-1.5">
                <RotateCw className="w-3.5 h-3.5 text-accent" />
                <span>Click or press Space to flip</span>
              </span>
              <span>{isFlipped ? 'Answer' : 'Prompt'}</span>
            </div>

          </div>

          {/* Navigation Controls */}
          <div className="flex items-center gap-3">
            <button
              type="button"
              onClick={handlePrev}
              className="p-2.5 rounded-lg border border-line hover:bg-subtle text-ink transition-colors"
              title="Previous card (Left arrow)"
              aria-label="Previous card"
            >
              <ChevronLeft className="w-5 h-5" />
            </button>

            <button
              type="button"
              onClick={() => setIsFlipped(prev => !prev)}
              className="px-5 py-2.5 rounded-lg bg-ink hover:opacity-85 text-canvas font-medium text-sm flex items-center gap-2 transition-opacity"
            >
              <RotateCw className="w-4 h-4" />
              <span>Flip Card</span>
            </button>

            <button
              type="button"
              onClick={handleNext}
              className="p-2.5 rounded-lg border border-line hover:bg-subtle text-ink transition-colors"
              title="Next card (Right arrow)"
              aria-label="Next card"
            >
              <ChevronRight className="w-5 h-5" />
            </button>
          </div>

        </div>
      )}

    </div>
  );
}
