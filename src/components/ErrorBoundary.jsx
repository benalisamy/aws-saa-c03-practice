import React from 'react';
import { ACTIVE_SESSION_KEY, HISTORY_KEY, RANDOM_SETTINGS_KEY, THEME_KEY } from '../utils/storage';

export default class ErrorBoundary extends React.Component {
  constructor(props) {
    super(props);
    this.state = { hasError: false, error: null };
  }

  static getDerivedStateFromError(error) {
    return { hasError: true, error };
  }

  componentDidCatch(error, errorInfo) {
    console.error("ErrorBoundary caught an error:", error, errorInfo);
  }

  handleClearActiveSession = () => {
    try {
      localStorage.removeItem(ACTIVE_SESSION_KEY);
      window.location.reload();
    } catch (e) {
      console.error(e);
      window.location.reload();
    }
  };

  handleResetAll = () => {
    if (window.confirm("CAUTION: This will permanently delete your stored exam history and all saved settings. Proceed?")) {
      try {
        localStorage.removeItem(ACTIVE_SESSION_KEY);
        localStorage.removeItem(HISTORY_KEY);
        localStorage.removeItem(RANDOM_SETTINGS_KEY);
        localStorage.removeItem(THEME_KEY);
        window.location.reload();
      } catch (e) {
        console.error(e);
        window.location.reload();
      }
    }
  };

  handleReload = () => {
    window.location.reload();
  };

  render() {
    if (this.state.hasError) {
      return (
        <div className="min-h-screen bg-canvas text-ink flex items-center justify-center p-6">
          <div className="max-w-md w-full bg-surface border border-line rounded-xl p-7 text-center space-y-5 shadow-sm">
            <div className="w-11 h-11 rounded-lg bg-rose-500/10 border border-rose-500/25 text-rose-600 dark:text-rose-400 flex items-center justify-center mx-auto text-lg font-semibold font-mono">
              !
            </div>
            <div className="space-y-1.5">
              <h1 className="text-lg font-semibold text-ink">An unexpected error occurred</h1>
              <p className="text-sm text-ink-secondary leading-relaxed">
                The application encountered a rendering issue. Your exam history is safe. You can reload or clear the in-progress session.
              </p>
            </div>

            {this.state.error && (
              <details className="text-left text-xs bg-subtle border border-line rounded-lg p-3 text-ink-secondary cursor-pointer">
                <summary className="font-medium text-rose-600 dark:text-rose-400">Technical details</summary>
                <div className="mt-2 font-mono text-[11px] text-ink-secondary overflow-x-auto max-h-24">
                  {this.state.error.toString()}
                </div>
              </details>
            )}

            <div className="flex flex-col sm:flex-row gap-2.5 pt-1">
              <button
                type="button"
                onClick={this.handleReload}
                className="flex-1 px-4 py-2.5 rounded-lg bg-subtle hover:bg-line text-ink font-medium text-sm border border-line transition-colors"
              >
                Reload Page
              </button>
              <button
                type="button"
                onClick={this.handleClearActiveSession}
                className="flex-1 px-4 py-2.5 rounded-lg bg-accent hover:bg-accent-hover text-accent-fg font-medium text-sm transition-colors"
              >
                Clear Stuck Session
              </button>
            </div>

            <div className="pt-3 border-t border-line">
              <button
                type="button"
                onClick={this.handleResetAll}
                className="text-xs text-ink-muted hover:text-rose-600 dark:hover:text-rose-400 transition-colors"
              >
                Factory Reset (Wipes History)
              </button>
            </div>
          </div>
        </div>
      );
    }

    return this.props.children;
  }
}
