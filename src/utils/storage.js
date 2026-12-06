export const HISTORY_KEY = 'aws_saa_history';
export const ACTIVE_SESSION_KEY = 'aws_saa_active_session';
export const THEME_KEY = 'aws_saa_theme_v2';
export const RANDOM_SETTINGS_KEY = 'aws_saa_random_settings';

/**
 * Compacts an attempt for storage:
 * Preserves essential scoring, timing, user choices, and option permutation (origIds).
 * Strips heavy static scenarios, explanations, and long option texts.
 * Reduces storage requirement by ~90% (from ~60KB to ~2.5KB per attempt).
 */
export function compactAttemptForStorage(attempt) {
  if (!attempt || !Array.isArray(attempt.questionDetails)) return attempt;
  return {
    ...attempt,
    timeLimitMinutes: attempt.timeLimitMinutes ?? null,
    questionDetails: attempt.questionDetails.map(q => ({
      id: q.id,
      title: q.title,
      domain: q.domain,
      userAnswers: q.userAnswers || [],
      correctAnswers: q.correctAnswers || [],
      isCorrect: !!q.isCorrect,
      isAnswered: !!q.isAnswered,
      isFlagged: !!q.isFlagged,
      // Store minimal option permutation IDs to rehydrate full texts and explanations
      origIds: (q.options || []).map(o => o.origId || o.id)
    }))
  };
}

/**
 * Rehydrates a compacted attempt from the master questions bank:
 * Restores full option texts, scenarios, and dynamically remaps explanation letters
 * to strictly match the shuffled option layout displayed during the attempt.
 */
export function rehydrateAttempt(attempt, questionsBank = []) {
  if (!attempt || !Array.isArray(attempt.questionDetails) || !questionsBank.length) return attempt;
  const bankMap = new Map(questionsBank.map(q => [q.id, q]));
  const letters = ['A', 'B', 'C', 'D', 'E', 'F'];

  const hydrated = attempt.questionDetails.map(q => {
    const base = bankMap.get(q.id);
    if (!base) {
      return {
        ...q,
        options: Array.isArray(q.options) ? q.options : [],
        correctAnswers: Array.isArray(q.correctAnswers) ? q.correctAnswers : [],
        userAnswers: Array.isArray(q.userAnswers) ? q.userAnswers : [],
        explanation: q.explanation || null
      };
    }

    let rehydratedOptions = [];
    let newCorrectAnswers = [];
    const remappedIncorrect = {};

    // Scenario A: Ultra-compact format with origIds
    if (Array.isArray(q.origIds) && q.origIds.length > 0) {
      const baseOptMap = new Map((base.options || []).map(o => [o.id, o]));
      const baseCorrectSet = new Set(base.correctAnswers || []);
      const validOrigIds =
        q.origIds.length === (base.options || []).length &&
        q.origIds.every(oid => baseOptMap.has(oid));

      if (validOrigIds) {
        rehydratedOptions = q.origIds.map((origId, idx) => {
          const newLetter = letters[idx] || String.fromCharCode(65 + idx);
          const origOpt = baseOptMap.get(origId);
          if (baseCorrectSet.has(origId)) {
            newCorrectAnswers.push(newLetter);
          } else if (base.explanation?.incorrectReasons?.[origId]) {
            remappedIncorrect[newLetter] = base.explanation.incorrectReasons[origId];
          }
          return {
            id: newLetter,
            origId: origId,
            text: origOpt.text
          };
        });
      } else {
        rehydratedOptions = (base.options || []).map(o => ({ ...o, origId: o.id }));
        newCorrectAnswers = [...(base.correctAnswers || [])];
        Object.assign(remappedIncorrect, base.explanation?.incorrectReasons || {});
      }
    } 
    // Scenario B: Legacy format with options array already present
    else if (Array.isArray(q.options) && q.options.length > 0) {
      rehydratedOptions = q.options;
      newCorrectAnswers = q.correctAnswers || [];
      const textToOrigId = new Map((base.options || []).map(o => [o.text, o.id]));
      for (const opt of q.options) {
        const origId = textToOrigId.get(opt.text) || opt.origId;
        if (base.explanation?.incorrectReasons && origId && base.explanation.incorrectReasons[origId]) {
          remappedIncorrect[opt.id] = base.explanation.incorrectReasons[origId];
        }
      }
    } else {
      rehydratedOptions = (base.options || []).map(o => ({ ...o, origId: o.id }));
      newCorrectAnswers = [...(base.correctAnswers || [])];
      Object.assign(remappedIncorrect, base.explanation?.incorrectReasons || {});
    }

    newCorrectAnswers = [...newCorrectAnswers].sort();
    const sortedIncorrect = {};
    Object.keys(remappedIncorrect)
      .sort()
      .forEach(k => {
        sortedIncorrect[k] = remappedIncorrect[k];
      });

    let remappedCorrect = base.explanation?.correctReason || '';
    if (newCorrectAnswers.length > 0) {
      const formattedPrefix = newCorrectAnswers.length > 1
        ? `Options ${newCorrectAnswers.join(' and ')} are correct:`
        : `Option ${newCorrectAnswers[0]} is correct:`;
      remappedCorrect = remappedCorrect.replace(
        /^(Option|Options)\s+[A-Za-z0-9,\s&and]+\s+(is|are)\s+correct:/i,
        formattedPrefix
      );
    }

    const hydratedExplanation = {
      ...(base.explanation || {}),
      correctReason: remappedCorrect,
      incorrectReasons: sortedIncorrect
    };

    return {
      ...base,
      ...q,
      options: rehydratedOptions,
      correctAnswers: newCorrectAnswers,
      explanation: hydratedExplanation,
      scenario: base.scenario,
      question: base.question
    };
  });

  return { ...attempt, questionDetails: hydrated };
}

/**
 * Persists an exam attempt with resilient quota management.
 */
export function saveExamAttempt(attempt) {
  try {
    let history = getExamHistory();
    const compacted = compactAttemptForStorage(attempt);

    history.unshift({
      ...compacted,
      id: 'attempt_' + Date.now(),
      date: new Date().toISOString()
    });
    // Keep last 15 attempts (now ~35KB total instead of ~3.6MB)
    history = history.slice(0, 15);

    // Resilient eviction loop in the rare event of tight storage limits
    while (history.length > 0) {
      try {
        localStorage.setItem(HISTORY_KEY, JSON.stringify(history));
        break;
      } catch (quotaErr) {
        if (history.length > 1) {
          history.pop();
        } else {
          console.warn("Storage quota exceeded, unable to persist attempt details", quotaErr);
          break;
        }
      }
    }
  } catch (err) {
    console.error("Failed to save exam attempt", err);
  }
}

export function getExamHistory() {
  try {
    const data = localStorage.getItem(HISTORY_KEY);
    if (!data) return [];
    const parsed = JSON.parse(data);
    if (!Array.isArray(parsed)) return [];
    return parsed.filter(
      item =>
        item &&
        typeof item === 'object' &&
        typeof item.id === 'string' &&
        typeof item.totalQuestions === 'number' &&
        typeof item.scaledScore === 'number'
    );
  } catch (err) {
    console.error("Failed to load exam history", err);
    return [];
  }
}

let activeSessionDebounceTimer = null;
let pendingDebouncedSession = null;

/**
 * Compacts an in-progress session to ultra-light format (< 4KB):
 * Avoids freezing the UI thread with 760KB JSON serialization on every answer click.
 */
export function compactActiveSession(session) {
  if (!session) return null;
  return {
    id: session.id,
    mode: session.mode,
    timeLimitMinutes: session.timeLimitMinutes,
    examTitle: session.examTitle,
    examSet: session.examSet,
    isFinalTest: session.isFinalTest,
    isRandomized: session.isRandomized !== false,
    startTime: session.startTime,
    deadlineAt: session.deadlineAt,
    timeSpentSeconds: Math.max(0, Number(session.timeSpentSeconds) || 0),
    currentIndex: session.currentIndex || 0,
    userAnswers: session.userAnswers || {},
    flaggedQuestions: session.flaggedQuestions || {},
    // Store question IDs + option order permutation
    questionRefs: (session.questions || []).map(q => ({
      id: q.id,
      origIds: (q.options || []).map(o => o.origId || o.id)
    }))
  };
}

function computeMonotonicTimeSpent(saved) {
  const savedTime = Math.max(0, Number(saved?.timeSpentSeconds) || 0);
  if (saved?.mode === 'timed' && saved?.deadlineAt) {
    const totalAllowed = (Number(saved.timeLimitMinutes) || 130) * 60;
    const remaining = Math.max(0, Math.ceil((saved.deadlineAt - Date.now()) / 1000));
    return Math.min(totalAllowed, Math.max(savedTime, totalAllowed - remaining));
  }
  return savedTime;
}

/**
 * Rehydrates a saved active session from the master bank.
 */
export function rehydrateActiveSession(saved, questionsBank = []) {
  if (!saved || typeof saved !== 'object') return null;

  const safeUserAnswers = (saved.userAnswers && typeof saved.userAnswers === 'object' && !Array.isArray(saved.userAnswers))
    ? saved.userAnswers
    : {};
  const safeFlagged = (saved.flaggedQuestions && typeof saved.flaggedQuestions === 'object' && !Array.isArray(saved.flaggedQuestions))
    ? saved.flaggedQuestions
    : {};
  const safeTimeSpent = computeMonotonicTimeSpent(saved);

  // If session is already in full legacy format with questions:
  if (Array.isArray(saved.questions) && saved.questions.length > 0 && saved.questions[0]?.options) {
    const maxIdx = Math.max(0, saved.questions.length - 1);
    const safeCurrentIndex = Math.min(Math.max(0, Number(saved.currentIndex) || 0), maxIdx);
    return {
      ...saved,
      isRandomized: saved.isRandomized !== false,
      currentIndex: safeCurrentIndex,
      timeSpentSeconds: safeTimeSpent,
      userAnswers: safeUserAnswers,
      flaggedQuestions: safeFlagged
    };
  }

  // Ultra-compact format with questionRefs:
  if (Array.isArray(saved.questionRefs) && saved.questionRefs.length > 0 && questionsBank.length > 0) {
    const bankMap = new Map(questionsBank.map(q => [q.id, q]));
    const letters = ['A', 'B', 'C', 'D', 'E', 'F'];

    const fullQuestions = saved.questionRefs.map(ref => {
      const base = bankMap.get(ref?.id);
      if (!base) return null;

      const baseOptions = Array.isArray(base.options) ? base.options : [];
      const baseOptMap = new Map(baseOptions.map(o => [o.id, o]));
      const baseCorrectSet = new Set(base.correctAnswers || []);
      const newCorrect = [];
      const newIncorrect = {};
      let rehydratedOptions = [];

      const hasValidOrigIds =
        Array.isArray(ref.origIds) &&
        ref.origIds.length === baseOptions.length &&
        baseOptions.length > 0 &&
        ref.origIds.every(oid => baseOptMap.has(oid));

      if (hasValidOrigIds) {
        rehydratedOptions = ref.origIds.map((origId, idx) => {
          const newLetter = letters[idx] || String.fromCharCode(65 + idx);
          const origOpt = baseOptMap.get(origId);
          if (baseCorrectSet.has(origId)) {
            newCorrect.push(newLetter);
          } else if (base.explanation?.incorrectReasons?.[origId]) {
            newIncorrect[newLetter] = base.explanation.incorrectReasons[origId];
          }
          return {
            id: newLetter,
            origId: origId,
            text: origOpt.text
          };
        });
      } else {
        rehydratedOptions = baseOptions.map(o => ({ ...o, origId: o.id }));
        newCorrect.push(...(base.correctAnswers || []));
        Object.assign(newIncorrect, base.explanation?.incorrectReasons || {});
      }

      newCorrect.sort();
      const sortedIncorrect = {};
      Object.keys(newIncorrect)
        .sort()
        .forEach(k => {
          sortedIncorrect[k] = newIncorrect[k];
        });

      let remappedCorrect = base.explanation?.correctReason || '';
      if (newCorrect.length > 0) {
        const prefix = newCorrect.length > 1
          ? `Options ${newCorrect.join(' and ')} are correct:`
          : `Option ${newCorrect[0]} is correct:`;
        remappedCorrect = remappedCorrect.replace(
          /^(Option|Options)\s+[A-Za-z0-9,\s&and]+\s+(is|are)\s+correct:/i,
          prefix
        );
      }

      return {
        ...base,
        options: rehydratedOptions,
        correctAnswers: newCorrect,
        explanation: {
          ...(base.explanation || {}),
          correctReason: remappedCorrect,
          incorrectReasons: sortedIncorrect
        }
      };
    }).filter(Boolean);

    const maxIdx = Math.max(0, fullQuestions.length - 1);
    const safeCurrentIndex = Math.min(Math.max(0, Number(saved.currentIndex) || 0), maxIdx);

    return {
      ...saved,
      isRandomized: saved.isRandomized !== false,
      currentIndex: safeCurrentIndex,
      timeSpentSeconds: safeTimeSpent,
      userAnswers: safeUserAnswers,
      flaggedQuestions: safeFlagged,
      questions: fullQuestions
    };
  }

  return null;
}

export function saveActiveSession(session) {
  if (activeSessionDebounceTimer) {
    clearTimeout(activeSessionDebounceTimer);
    activeSessionDebounceTimer = null;
  }
  pendingDebouncedSession = null;
  try {
    if (!session) {
      localStorage.removeItem(ACTIVE_SESSION_KEY);
      return { ok: true };
    }
    const payload = JSON.stringify(compactActiveSession(session));
    try {
      localStorage.setItem(ACTIVE_SESSION_KEY, payload);
      return { ok: true };
    } catch (quotaErr) {
      // Evict oldest history item (if > 1) and retry once on quota pressure
      try {
        const history = getExamHistory();
        if (history.length > 1) {
          history.pop();
          localStorage.setItem(HISTORY_KEY, JSON.stringify(history));
          localStorage.setItem(ACTIVE_SESSION_KEY, payload);
          return { ok: true };
        }
      } catch (retryErr) {
        console.warn("Failed to save active session after history eviction", retryErr);
        return { ok: false, error: retryErr };
      }
      console.warn("Failed to save active session to localStorage (quota or disabled)", quotaErr);
      return { ok: false, error: quotaErr };
    }
  } catch (err) {
    console.warn("Failed to save active session to localStorage (quota or disabled)", err);
    return { ok: false, error: err };
  }
}

export function saveActiveSessionDebounced(session, delay = 250) {
  pendingDebouncedSession = session;
  if (activeSessionDebounceTimer) {
    clearTimeout(activeSessionDebounceTimer);
  }
  activeSessionDebounceTimer = setTimeout(() => {
    const toSave = pendingDebouncedSession;
    activeSessionDebounceTimer = null;
    pendingDebouncedSession = null;
    if (toSave) {
      saveActiveSession(toSave);
    }
  }, delay);
}

export function flushActiveSessionSave() {
  if (activeSessionDebounceTimer && pendingDebouncedSession) {
    saveActiveSession(pendingDebouncedSession);
  }
}

export function getActiveSession(questionsBank = [], { isBankLoading = false } = {}) {
  try {
    const data = localStorage.getItem(ACTIVE_SESSION_KEY);
    if (!data) return null;
    const parsed = JSON.parse(data);
    if (!parsed || typeof parsed !== 'object') {
      localStorage.removeItem(ACTIVE_SESSION_KEY);
      return null;
    }

    const hasLegacyQuestions =
      Array.isArray(parsed.questions) &&
      parsed.questions.length > 0 &&
      parsed.questions[0]?.options;
    const hasCompactRefs =
      Array.isArray(parsed.questionRefs) &&
      parsed.questionRefs.length > 0;

    // Never wipe a compact saved session while the master question bank is still loading or unavailable
    if (hasCompactRefs && !hasLegacyQuestions) {
      if (isBankLoading || !Array.isArray(questionsBank) || questionsBank.length === 0) {
        return null;
      }
    }

    const rehydrated = rehydrateActiveSession(parsed, questionsBank);
    if (
      rehydrated && 
      Array.isArray(rehydrated.questions) && 
      rehydrated.questions.length > 0 &&
      rehydrated.userAnswers && 
      typeof rehydrated.userAnswers === 'object'
    ) {
      return rehydrated;
    }

    // Only discard if parsing produced an unrecoverable/empty session while bank is available
    if (!isBankLoading && (!hasCompactRefs || (Array.isArray(questionsBank) && questionsBank.length > 0))) {
      localStorage.removeItem(ACTIVE_SESSION_KEY);
    }
    return null;
  } catch (err) {
    console.error("Failed to load active session, clearing corrupt state", err);
    try { localStorage.removeItem(ACTIVE_SESSION_KEY); } catch(e) {}
    return null;
  }
}

export function clearActiveSession() {
  if (activeSessionDebounceTimer) {
    clearTimeout(activeSessionDebounceTimer);
    activeSessionDebounceTimer = null;
  }
  pendingDebouncedSession = null;
  try {
    localStorage.removeItem(ACTIVE_SESSION_KEY);
  } catch (err) {
    console.error("Failed to clear active session", err);
  }
}

export function getAggregateStats() {
  const history = getExamHistory();
  if (!history || history.length === 0) {
    return {
      totalTests: 0,
      timedExamsCount: 0,
      avgScore: 0,
      passRate: 0,
      bestScore: 0,
      reviewCount: 0
    };
  }

  // Strictly isolate timed exam attempts from review-mode runs so open-book practice never inflates mock metrics
  const timedHistory = history.filter(h => h.mode === 'timed');
  const reviewCount = history.filter(h => h.mode === 'review').length;

  const timedCount = timedHistory.length;
  let passRate = 0;
  let avgScore = 0;
  let bestScore = 0;

  if (timedCount > 0) {
    const passedCount = timedHistory.filter(h => h.passed).length;
    passRate = Math.round((passedCount / timedCount) * 100);
    avgScore = Math.round(timedHistory.reduce((acc, curr) => acc + (curr.scaledScore || 0), 0) / timedCount);
    bestScore = Math.max(...timedHistory.map(h => h.scaledScore || 0));
  }

  return {
    totalTests: history.length,
    timedExamsCount: timedCount,
    avgScore,
    passRate,
    bestScore,
    reviewCount
  };
}

export function getRandomSettings() {
  const defaults = { shuffleQuestions: true, shuffleOptions: true };
  try {
    const data = localStorage.getItem(RANDOM_SETTINGS_KEY);
    if (!data) {
      return defaults;
    }
    const parsed = JSON.parse(data);
    if (!parsed || typeof parsed !== 'object' || Array.isArray(parsed)) {
      return defaults;
    }
    return {
      shuffleQuestions: parsed.shuffleQuestions !== false,
      shuffleOptions: parsed.shuffleOptions !== false
    };
  } catch (err) {
    console.error("Failed to load random settings", err);
    return defaults;
  }
}

export function saveRandomSettings(settings) {
  try {
    localStorage.setItem(RANDOM_SETTINGS_KEY, JSON.stringify(settings));
  } catch (err) {
    console.error("Failed to save random settings", err);
  }
}

export function getSavedTheme() {
  try {
    const saved = localStorage.getItem(THEME_KEY);
    if (saved === null) return false;
    const parsed = JSON.parse(saved);
    return typeof parsed === 'boolean' ? parsed : false;
  } catch (err) {
    return false;
  }
}

export function saveTheme(isDark) {
  try {
    localStorage.setItem(THEME_KEY, JSON.stringify(isDark));
  } catch (err) {
    console.error("Failed to persist theme preference", err);
  }
}
