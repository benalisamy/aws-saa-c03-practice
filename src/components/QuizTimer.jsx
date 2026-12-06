import React, { useEffect, useState, useRef } from 'react';
import { Clock, Pause, Play, AlertTriangle } from 'lucide-react';
import { formatTime } from '../utils/scoring';

export default function QuizTimer({
  initialSeconds = 130 * 60,
  deadlineAt,
  onTimeExpired,
  onTick,
  isPaused = false,
  setIsPaused,
  allowPause = false
}) {
  const getSecondsLeft = () => {
    if (deadlineAt) {
      return Math.max(0, Math.ceil((deadlineAt - Date.now()) / 1000));
    }
    return Math.max(0, initialSeconds);
  };

  const [secondsLeft, setSecondsLeft] = useState(getSecondsLeft);
  const expiredRef = useRef(false);
  const onTimeExpiredRef = useRef(onTimeExpired);
  const onTickRef = useRef(onTick);

  useEffect(() => {
    onTimeExpiredRef.current = onTimeExpired;
  }, [onTimeExpired]);

  useEffect(() => {
    onTickRef.current = onTick;
  }, [onTick]);

  // Reset expiration guard when a new session deadline starts
  useEffect(() => {
    expiredRef.current = false;
    setSecondsLeft(getSecondsLeft());
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [deadlineAt]);

  useEffect(() => {
    if (deadlineAt) {
      const checkDeadline = () => {
        const remaining = Math.max(0, Math.ceil((deadlineAt - Date.now()) / 1000));
        setSecondsLeft(remaining);
        if (onTickRef.current) onTickRef.current(remaining);

        if (remaining <= 0 && !expiredRef.current) {
          expiredRef.current = true;
          if (onTimeExpiredRef.current) onTimeExpiredRef.current();
        }
      };

      checkDeadline();
      const interval = setInterval(checkDeadline, 1000);
      return () => clearInterval(interval);
    } else {
      if (isPaused) return;

      const timer = setInterval(() => {
        setSecondsLeft(prev => {
          const next = Math.max(0, prev - 1);
          if (onTickRef.current) onTickRef.current(next);
          if (next <= 0 && !expiredRef.current) {
            expiredRef.current = true;
            if (onTimeExpiredRef.current) onTimeExpiredRef.current();
          }
          return next;
        });
      }, 1000);

      return () => clearInterval(timer);
    }
  }, [deadlineAt, isPaused]);

  const isLowTime = secondsLeft <= 300; // < 5 mins
  const isMediumTime = secondsLeft <= 900 && secondsLeft > 300; // < 15 mins

  return (
    <div className="flex items-center gap-1.5">
      <div
        className={`flex items-center gap-1.5 px-2.5 py-1 rounded-md border text-xs font-mono font-medium tabular-nums transition-colors ${
          isLowTime
            ? 'bg-rose-500/10 border-rose-500/40 text-rose-700 dark:text-rose-400 animate-pulse'
            : isMediumTime
              ? 'bg-amber-500/10 border-amber-500/35 text-accent'
              : 'bg-sidebar border-line text-ink'
        }`}
        role="timer"
        aria-live={isLowTime ? 'assertive' : 'polite'}
        aria-label={`Time remaining: ${formatTime(secondsLeft)}`}
      >
        {isLowTime ? (
          <AlertTriangle className="w-3.5 h-3.5 text-rose-600 dark:text-rose-400" />
        ) : (
          <Clock className="w-3.5 h-3.5 text-ink-muted" />
        )}
        <span>{formatTime(secondsLeft)}</span>
      </div>

      {allowPause && setIsPaused && (
        <button
          type="button"
          onClick={() => setIsPaused(!isPaused)}
          className="p-1.5 rounded-md bg-sidebar hover:bg-subtle text-ink-secondary hover:text-ink border border-line transition-colors"
          title={isPaused ? 'Resume Timer' : 'Pause Timer'}
        >
          {isPaused ? <Play className="w-3.5 h-3.5 fill-current text-emerald-600 dark:text-emerald-400" /> : <Pause className="w-3.5 h-3.5" />}
        </button>
      )}
    </div>
  );
}
