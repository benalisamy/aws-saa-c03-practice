import { useState, useEffect, useCallback } from 'react';
import { getExamHistory, getAggregateStats } from '../utils/storage';

export function useExamHistory() {
  const [examHistory, setExamHistory] = useState([]);
  const [stats, setStats] = useState({ totalTests: 0, avgScore: 0, passRate: 0, bestScore: 0 });

  const refreshHistory = useCallback(() => {
    setExamHistory(getExamHistory());
    setStats(getAggregateStats());
  }, []);

  useEffect(() => {
    refreshHistory();
  }, [refreshHistory]);

  return {
    examHistory,
    stats,
    refreshHistory
  };
}
