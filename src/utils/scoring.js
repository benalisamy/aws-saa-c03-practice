export const PASSING_SCORE = 720; // Practice target aligned with the AWS 100-1000 scale threshold
export const PASSING_PERCENTAGE = 69; // ~69.2% raw accuracy reaches >= 720 linearly on a 65-item practice set (45/65 = 723)

/**
 * Calculates results for an exam or practice session.
 * NOTE (Psychometric disclaimer): This formula provides an estimated practice score
 * calculated linearly across all sample items. The official AWS SAA-C03 exam converts
 * scores onto a 100-1000 scale using statistical equating across 50 scored items and
 * 15 unscored experimental items.
 */
export function calculateQuizResults(
  questions, 
  userAnswers, 
  timeSpentSeconds, 
  mode = 'timed', 
  flaggedQuestions = {}
) {
  let correctCount = 0;
  let incorrectCount = 0;
  let unansweredCount = 0;

  const domainStats = {};
  const questionDetails = [];

  questions.forEach(q => {
    const userSelected = userAnswers[q.id] || [];
    const correctAnswers = q.correctAnswers || [];
    const isFlagged = !!flaggedQuestions[q.id];

    // Init domain stats if not present
    if (!domainStats[q.domain]) {
      domainStats[q.domain] = {
        name: q.domain,
        total: 0,
        correct: 0,
        percentage: 0
      };
    }
    domainStats[q.domain].total += 1;

    let isCorrect = false;
    let isAnswered = userSelected.length > 0;

    if (!isAnswered) {
      unansweredCount += 1;
    } else {
      // Check if exact match for single or multi-choice (strict set equality)
      const sortedUser = [...userSelected].sort().join(',');
      const sortedCorrect = [...correctAnswers].sort().join(',');

      if (sortedUser === sortedCorrect) {
        isCorrect = true;
        correctCount += 1;
        domainStats[q.domain].correct += 1;
      } else {
        incorrectCount += 1;
      }
    }

    questionDetails.push({
      id: q.id,
      title: q.title,
      question: q.question,
      domain: q.domain,
      services: q.services,
      scenario: q.scenario,
      options: q.options,
      correctAnswers: q.correctAnswers,
      userAnswers: userSelected,
      isCorrect,
      isAnswered,
      isFlagged,
      explanation: q.explanation
    });
  });

  // Calculate domain percentages
  Object.keys(domainStats).forEach(dom => {
    const item = domainStats[dom];
    item.percentage = item.total > 0 ? Math.round((item.correct / item.total) * 100) : 0;
  });

  const totalQuestions = questions.length;
  const rawRatio = totalQuestions > 0 ? (correctCount / totalQuestions) : 0;
  const percentage = Math.round(rawRatio * 100);
  
  // Linear practice score estimate between 100 and 1000
  const scaledScore = Math.min(1000, Math.max(100, Math.round(100 + 900 * rawRatio)));
  const passed = scaledScore >= PASSING_SCORE;

  return {
    totalQuestions,
    correctCount,
    incorrectCount,
    unansweredCount,
    percentage,
    scaledScore, // Kept for storage & UI compatibility
    estimatedScore: scaledScore, // Explicit semantic alias
    isEstimatedScore: true,
    scoreDisclaimer: "Estimated practice score (linear scaling on 100-1000 across all practice items). Official AWS SAA-C03 exams use statistical equating across 50 scored and 15 unscored items.",
    passed,
    timeSpentSeconds,
    mode,
    domainStats: Object.values(domainStats),
    questionDetails
  };
}

export function formatTime(seconds) {
  const mins = Math.floor(seconds / 60);
  const secs = seconds % 60;
  return `${mins.toString().padStart(2, '0')}:${secs.toString().padStart(2, '0')}`;
}

export function formatDuration(seconds) {
  const hours = Math.floor(seconds / 3600);
  const mins = Math.floor((seconds % 3600) / 60);
  const secs = seconds % 60;
  if (hours > 0) {
    return `${hours}h ${mins}m`;
  }
  return `${mins}m ${secs}s`;
}
