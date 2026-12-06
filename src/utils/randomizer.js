/**
 * Utility functions for true randomization of questions and options.
 * Eliminates all position biases, memorization biases, and pattern exploits.
 */

/**
 * Shuffles an array in-place or returns a new shuffled array using Fisher-Yates algorithm.
 */
export function shuffleArray(arr) {
  const result = [...arr];
  for (let i = result.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [result[i], result[j]] = [result[j], result[i]];
  }
  return result;
}

/**
 * Randomizes options for a single question:
 * - Shuffles options randomly
 * - Reassigns IDs: 'A', 'B', 'C', 'D'
 * - Remaps correctAnswers to the new letter
 * - Remaps explanation.incorrectReasons to the new letters
 * - Updates explanation.correctReason with the new letter
 */
export function randomizeQuestionOptions(q) {
  if (!q || !q.options || q.options.length === 0) return q;

  const originalCorrect = new Set(q.correctAnswers || []);
  const origIncorrectReasons = q.explanation?.incorrectReasons || {};

  // Shuffle the options
  const shuffledOptions = shuffleArray(q.options);
  const letters = ['A', 'B', 'C', 'D', 'E', 'F'];

  const newCorrectAnswers = [];
  const newIncorrectReasons = {};

  const newOptions = shuffledOptions.map((opt, index) => {
    const newId = letters[index] || String.fromCharCode(65 + index);
    if (originalCorrect.has(opt.id)) {
      newCorrectAnswers.push(newId);
    } else if (origIncorrectReasons[opt.id]) {
      newIncorrectReasons[newId] = origIncorrectReasons[opt.id];
    }
    return {
      ...opt,
      id: newId,
      origId: opt.origId || opt.id
    };
  });

  // Clone explanation and sort answer/distractor keys deterministically
  newCorrectAnswers.sort();
  const sortedIncorrectReasons = {};
  Object.keys(newIncorrectReasons)
    .sort()
    .forEach(key => {
      sortedIncorrectReasons[key] = newIncorrectReasons[key];
    });
  let updatedExplanation = q.explanation ? { ...q.explanation } : {};
  if (updatedExplanation.incorrectReasons) {
    updatedExplanation.incorrectReasons = sortedIncorrectReasons;
  }
  if (Array.isArray(updatedExplanation.cheatSheet)) {
    updatedExplanation.cheatSheet = [...updatedExplanation.cheatSheet];
  }

  // Update "Option X is correct:" or "Options X and Y are correct:" prefix in correctReason
  if (updatedExplanation.correctReason && newCorrectAnswers.length > 0) {
    const formattedPrefix = newCorrectAnswers.length > 1
      ? `Options ${newCorrectAnswers.join(' and ')} are correct:`
      : `Option ${newCorrectAnswers[0]} is correct:`;

    updatedExplanation.correctReason = updatedExplanation.correctReason.replace(
      /^(Option|Options)\s+[A-Za-z0-9,\s&and]+\s+(is|are)\s+correct:/i,
      formattedPrefix
    );
  }

  return {
    ...q,
    options: newOptions,
    correctAnswers: newCorrectAnswers,
    explanation: updatedExplanation
  };
}

/**
 * Prepares questions for an exam session:
 * - Randomizes question order (if shuffleQuestions = true)
 * - Randomizes answer options A/B/C/D (if shuffleOptions = true)
 */
export function prepareQuizQuestions(questions, { shuffleQuestions = true, shuffleOptions = true } = {}) {
  if (!questions || !Array.isArray(questions)) return [];

  let list = shuffleQuestions ? shuffleArray(questions) : [...questions];
  if (shuffleOptions) {
    list = list.map(q => randomizeQuestionOptions(q));
  } else {
    list = list.map(q => ({
      ...q,
      options: (q.options || []).map(opt => ({
        ...opt,
        origId: opt.origId || opt.id
      }))
    }));
  }
  return list;
}
