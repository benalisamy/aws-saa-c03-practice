import { useState, useEffect } from 'react';
import { getRandomSettings, saveRandomSettings, getSavedTheme, saveTheme } from '../utils/storage';

export function useExamSettings() {
  const [isDark, setIsDark] = useState(() => getSavedTheme());
  const [randomSettings, setRandomSettings] = useState(() => getRandomSettings());

  useEffect(() => {
    if (isDark) {
      document.documentElement.classList.add('dark');
    } else {
      document.documentElement.classList.remove('dark');
    }
    saveTheme(isDark);
  }, [isDark]);

  const toggleTheme = () => {
    setIsDark(prev => !prev);
  };

  const handleToggleRandomSetting = (key) => {
    setRandomSettings(prev => {
      const updated = { ...prev, [key]: !prev[key] };
      saveRandomSettings(updated);
      return updated;
    });
  };

  return {
    isDark,
    toggleTheme,
    randomSettings,
    handleToggleRandomSetting
  };
}
