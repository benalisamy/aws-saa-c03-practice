import React, { useState } from 'react';
import { BookOpen, Layers, Compass, Moon, Sun, Target, Menu, X } from 'lucide-react';

export default function Navbar({
  currentView,
  setView,
  activeSession,
  onResumeSession,
  isDark,
  toggleTheme,
  stats = {}
}) {
  const [isMobileOpen, setIsMobileOpen] = useState(false);

  // Distraction-free exam mode hides the app sidebar; QuizView provides its own exit bar
  if (currentView === 'quiz') {
    return null;
  }

  const navItems = [
    { id: 'home', label: 'Practice Exams', icon: Layers },
    { id: 'drills', label: 'Topic Drills', icon: Target },
    { id: 'flashcards', label: 'Flashcards', icon: BookOpen },
    { id: 'studyGuide', label: 'Study Guide', icon: Compass },
  ];

  const handleNavigate = (id) => {
    setView(id);
    setIsMobileOpen(false);
  };

  const renderSidebarContent = () => (
    <div className="flex flex-col justify-between h-full">
      <div>
        {/* Brand Header */}
        <button
          type="button"
          onClick={() => handleNavigate('home')}
          className="flex items-start gap-2.5 text-left px-2.5 py-1 group w-full"
        >
          <span className="w-2 h-2 rounded-full bg-accent mt-2.5 shrink-0" />
          <div>
            <div className="font-serif text-[22px] font-medium tracking-tight text-ink leading-none">
              SAA-C03
            </div>
            <p className="text-[11px] font-mono text-ink-muted mt-1.5 tracking-wide">
              AWS Architect · 2026–2027
            </p>
          </div>
        </button>

        {/* Primary Navigation */}
        <nav className="mt-8 space-y-1" aria-label="Workspace navigation">
          {navItems.map(({ id, label, icon: Icon }) => {
            const isActive = currentView === id || (id === 'home' && (currentView === 'results' || currentView === 'review'));
            return (
              <button
                key={id}
                type="button"
                onClick={() => handleNavigate(id)}
                className={`relative w-full px-3 py-2 rounded-lg text-[13.5px] transition-colors flex items-center gap-2.5 text-left ${
                  isActive
                    ? 'bg-subtle text-ink font-medium'
                    : 'text-ink-secondary hover:text-ink hover:bg-subtle/60'
                }`}
              >
                {isActive && (
                  <span className="absolute left-0 top-1.5 bottom-1.5 w-[2px] rounded-full bg-accent" />
                )}
                <Icon className={`w-4 h-4 shrink-0 ${isActive ? 'text-ink' : 'text-ink-muted'}`} />
                <span>{label}</span>
              </button>
            );
          })}
        </nav>

        {/* Active Session Resume Callout */}
        {activeSession && (
          <div className="mt-6 p-3.5 rounded-lg bg-canvas border border-line space-y-2.5">
            <div className="flex items-center gap-2 text-xs font-medium text-ink">
              <span className="w-1.5 h-1.5 rounded-full bg-emerald-600 dark:bg-emerald-400 shrink-0" />
              <span>Session in progress</span>
            </div>
            <p className="text-[11px] text-ink-secondary leading-relaxed line-clamp-2">
              {activeSession.examTitle || 'Saved exam session'}
            </p>
            <button
              type="button"
              onClick={() => {
                setIsMobileOpen(false);
                if (onResumeSession) {
                  onResumeSession();
                } else {
                  setView('quiz');
                }
              }}
              className="w-full py-1.5 px-3 rounded-md bg-ink hover:opacity-85 text-canvas text-xs font-medium transition-opacity"
            >
              Resume Session
            </button>
          </div>
        )}
      </div>

      {/* Bottom Progress Summary & Theme Switch */}
      <div className="pt-6 border-t border-line space-y-4">
        <div className="px-2 space-y-2">
          <p className="text-[11px] font-mono uppercase tracking-wider text-ink-muted">
            Progress
          </p>
          <div className="space-y-1.5 text-xs">
            <div className="flex items-center justify-between">
              <span className="text-ink-secondary">Completed</span>
              <span className="font-mono font-medium text-ink tabular-nums">
                {stats.totalTests || 0}
              </span>
            </div>
            <div className="flex items-center justify-between">
              <span className="text-ink-secondary">Avg Score</span>
              <span className="font-mono font-medium text-ink tabular-nums">
                {stats.timedExamsCount > 0 ? `${stats.avgScore}/1000` : '—'}
              </span>
            </div>
            <div className="flex items-center justify-between">
              <span className="text-ink-secondary">Pass Rate (≥720)</span>
              <span className="font-mono font-medium text-ink tabular-nums">
                {stats.timedExamsCount > 0 ? `${stats.passRate}%` : '—'}
              </span>
            </div>
          </div>
        </div>

        <button
          type="button"
          onClick={toggleTheme}
          className="w-full px-3 py-2 rounded-lg border border-line bg-canvas hover:bg-subtle text-xs font-medium text-ink-secondary hover:text-ink flex items-center justify-between transition-colors"
          title={isDark ? 'Switch to Light Mode' : 'Switch to Dark Mode'}
          aria-label={isDark ? 'Switch to Light Mode' : 'Switch to Dark Mode'}
        >
          <span>{isDark ? 'Dark Mode' : 'Light Mode'}</span>
          {isDark ? <Moon className="w-3.5 h-3.5" /> : <Sun className="w-3.5 h-3.5 text-accent" />}
        </button>
      </div>
    </div>
  );

  return (
    <>
      {/* Desktop Fixed Left Sidebar */}
      <aside className="hidden lg:flex w-[256px] shrink-0 h-screen sticky top-0 bg-sidebar border-r border-line flex-col px-4 py-6 transition-colors">
        {renderSidebarContent()}
      </aside>

      {/* Mobile Header Bar */}
      <header className="lg:hidden sticky top-0 z-40 h-14 bg-sidebar/95 backdrop-blur border-b border-line px-4 flex items-center justify-between gap-3">
        <div className="flex items-center gap-2.5">
          <button
            type="button"
            onClick={() => setIsMobileOpen(true)}
            className="p-1.5 rounded-lg text-ink-secondary hover:text-ink hover:bg-subtle transition-colors"
            aria-label="Open navigation menu"
          >
            <Menu className="w-5 h-5" />
          </button>
          <button
            type="button"
            onClick={() => handleNavigate('home')}
            className="font-serif text-lg font-medium tracking-tight text-ink"
          >
            SAA-C03
          </button>
        </div>

        <div className="flex items-center gap-2">
          {activeSession && (
            <button
              type="button"
              onClick={() => (onResumeSession ? onResumeSession() : setView('quiz'))}
              className="px-2.5 py-1 rounded-md bg-ink text-canvas text-xs font-medium"
            >
              Resume
            </button>
          )}
          <button
            type="button"
            onClick={toggleTheme}
            className="p-1.5 rounded-lg text-ink-secondary hover:text-ink hover:bg-subtle transition-colors"
            aria-label={isDark ? 'Switch to Light Mode' : 'Switch to Dark Mode'}
          >
            {isDark ? <Moon className="w-4 h-4" /> : <Sun className="w-4 h-4 text-accent" />}
          </button>
        </div>
      </header>

      {/* Mobile Slide-Over Drawer */}
      {isMobileOpen && (
        <div className="lg:hidden fixed inset-0 z-50 flex">
          <div
            className="fixed inset-0 bg-black/40 backdrop-blur-xs"
            onClick={() => setIsMobileOpen(false)}
          />
          <div className="relative w-[272px] max-w-[85vw] h-full bg-sidebar border-r border-line p-4 z-10 flex flex-col">
            <div className="flex justify-end mb-2">
              <button
                type="button"
                onClick={() => setIsMobileOpen(false)}
                className="p-1.5 rounded-lg text-ink-secondary hover:text-ink hover:bg-subtle"
                aria-label="Close navigation menu"
              >
                <X className="w-4 h-4" />
              </button>
            </div>
            <div className="flex-1 overflow-y-auto">
              {renderSidebarContent()}
            </div>
          </div>
        </div>
      )}
    </>
  );
}
