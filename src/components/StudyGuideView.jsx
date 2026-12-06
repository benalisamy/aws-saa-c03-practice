import React, { useState, useMemo } from 'react';
import {
  Lightbulb,
  CheckCircle2,
  Search
} from 'lucide-react';
import studyData from '../data/studyGuide.json';
import commonScenarios from '../data/commonScenarios.json';

export default function StudyGuideView() {
  const [activeTab, setActiveTab] = useState('scenarios'); // 'scenarios' | 'cheat-sheets'
  const [selectedCategory, setSelectedCategory] = useState('All');
  const [selectedDomain, setSelectedDomain] = useState('All');
  const [searchQuery, setSearchQuery] = useState('');

  const categories = useMemo(() => {
    return ['All', ...Array.from(new Set(studyData.map(item => item.category)))];
  }, []);

  const filteredTopics = useMemo(() => {
    return selectedCategory === 'All'
      ? studyData
      : studyData.filter(item => item.category === selectedCategory);
  }, [selectedCategory]);

  // Exact domain strings preserved to match commonScenarios.json keys
  const domains = useMemo(() => {
    return [
      'All',
      'Domain 1: Design Secure Architectures',
      'Domain 2: Design Resilient Architectures',
      'Domain 3: High-Performing Architectures',
      'Domain 4: Design Cost-Optimized Architectures'
    ];
  }, []);

  const filteredScenarios = useMemo(() => {
    return commonScenarios.filter(item => {
      const matchesDomain = selectedDomain === 'All' || item.domain === selectedDomain;
      if (!matchesDomain) return false;

      if (!searchQuery.trim()) return true;
      const query = searchQuery.toLowerCase();

      return (
        item.scenario.toLowerCase().includes(query) ||
        item.solution.toLowerCase().includes(query) ||
        item.keyService.toLowerCase().includes(query) ||
        item.topic.toLowerCase().includes(query) ||
        (item.keywords && item.keywords.some(k => k.toLowerCase().includes(query)))
      );
    });
  }, [selectedDomain, searchQuery]);

  return (
    <div className="max-w-4xl mx-auto px-6 sm:px-12 py-10 sm:py-16 space-y-10">

      {/* Header */}
      <header className="space-y-3">
        <p className="text-xs font-mono uppercase tracking-[0.14em] text-accent">
          SAA-C03 Architecture Reference
        </p>
        <h1 className="font-serif text-4xl font-medium tracking-tight text-ink leading-tight">
          Study Guide &amp; Decision Rules
        </h1>
        <p className="text-[15.5px] text-ink-secondary leading-relaxed">
          Searchable architecture rules and side-by-side AWS service comparison matrices.
        </p>
      </header>

      {/* Underlined Primary Tabs */}
      <div className="border-b border-line flex items-center gap-7 text-sm">
        <button
          type="button"
          onClick={() => setActiveTab('scenarios')}
          className={`pb-3 -mb-px flex items-center gap-2 transition-colors ${
            activeTab === 'scenarios'
              ? 'border-b-2 border-ink text-ink font-medium'
              : 'text-ink-secondary hover:text-ink'
          }`}
        >
          <span>Scenario Rules</span>
          <span className="font-mono text-xs text-ink-muted tabular-nums">{commonScenarios.length}</span>
        </button>

        <button
          type="button"
          onClick={() => setActiveTab('cheat-sheets')}
          className={`pb-3 -mb-px flex items-center gap-2 transition-colors ${
            activeTab === 'cheat-sheets'
              ? 'border-b-2 border-ink text-ink font-medium'
              : 'text-ink-secondary hover:text-ink'
          }`}
        >
          <span>Comparison Matrices</span>
          <span className="font-mono text-xs text-ink-muted tabular-nums">{studyData.length}</span>
        </button>
      </div>

      {/* VIEW 1: SCENARIO DECISION RULES */}
      {activeTab === 'scenarios' && (
        <div className="space-y-8">

          <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4">
            <div className="relative flex-1">
              <Search className="w-4 h-4 absolute left-3.5 top-1/2 -translate-y-1/2 text-ink-muted" />
              <input
                type="text"
                placeholder="Search rules (e.g., RPO, WAF, SAML, gp3, Athena)..."
                value={searchQuery}
                onChange={(e) => setSearchQuery(e.target.value)}
                className="w-full pl-10 pr-16 py-2.5 bg-canvas border border-line rounded-lg text-sm text-ink placeholder-ink-muted focus:outline-none focus:border-ink transition-colors"
              />
              {searchQuery && (
                <button
                  type="button"
                  onClick={() => setSearchQuery('')}
                  className="absolute right-3 top-1/2 -translate-y-1/2 text-xs text-ink-muted hover:text-ink"
                >
                  Clear
                </button>
              )}
            </div>

            <span className="text-xs font-mono text-ink-muted tabular-nums shrink-0">
              {filteredScenarios.length} matched
            </span>
          </div>

          <div className="flex items-center gap-2 overflow-x-auto pb-1 text-xs">
            {domains.map(d => {
              const label = d === 'All' ? 'All Domains' : d.split(':')[0];
              return (
                <button
                  key={d}
                  type="button"
                  onClick={() => setSelectedDomain(d)}
                  className={`px-3 py-1.5 rounded-md whitespace-nowrap font-medium border transition-colors ${
                    selectedDomain === d
                      ? 'bg-ink text-canvas border-ink'
                      : 'bg-canvas border-line text-ink-secondary hover:text-ink'
                  }`}
                >
                  {label}
                </button>
              );
            })}
          </div>

          <div className="divide-y divide-line border-t border-line">
            {filteredScenarios.map((item) => (
              <div key={item.id} className="py-6 space-y-3">
                <div className="flex flex-wrap items-center justify-between gap-2">
                  <span className="text-xs font-mono uppercase tracking-wider text-ink-muted">
                    {item.domain.split(':')[0]} · {item.topic}
                  </span>
                  <span className="text-xs font-medium text-accent">
                    {item.keyService}
                  </span>
                </div>

                <p className="text-[16px] font-medium text-ink leading-snug">
                  {item.scenario}
                </p>

                <div className="border-l-2 border-emerald-600 pl-4 py-0.5 space-y-1">
                  <span className="text-[11px] font-mono font-medium text-emerald-700 dark:text-emerald-400 uppercase tracking-wider flex items-center gap-1.5">
                    <CheckCircle2 className="w-3.5 h-3.5" />
                    <span>Recommended Architecture</span>
                  </span>
                  <p className="text-sm text-ink-secondary leading-relaxed">
                    {item.solution}
                  </p>
                </div>

                {item.keywords && (
                  <div className="flex flex-wrap gap-2 pt-1">
                    {item.keywords.map((kw, kIdx) => (
                      <button
                        key={kIdx}
                        type="button"
                        onClick={() => setSearchQuery(kw)}
                        className="text-xs font-mono text-ink-muted hover:text-ink transition-colors"
                      >
                        #{kw}
                      </button>
                    ))}
                  </div>
                )}
              </div>
            ))}
          </div>

          {filteredScenarios.length === 0 && (
            <div className="py-12 border-t border-line text-center space-y-2">
              <p className="text-ink-secondary text-sm">No rules match your filter.</p>
              <button
                type="button"
                onClick={() => { setSearchQuery(''); setSelectedDomain('All'); }}
                className="text-sm text-accent hover:underline font-medium"
              >
                Reset filters
              </button>
            </div>
          )}
        </div>
      )}

      {/* VIEW 2: COMPARISON MATRICES */}
      {activeTab === 'cheat-sheets' && (
        <div className="space-y-10">
          <div className="flex items-center gap-2 overflow-x-auto pb-1 text-xs">
            {categories.map(cat => (
              <button
                key={cat}
                type="button"
                onClick={() => setSelectedCategory(cat)}
                className={`px-3 py-1.5 rounded-md whitespace-nowrap font-medium border transition-colors ${
                  selectedCategory === cat
                    ? 'bg-ink text-canvas border-ink'
                    : 'bg-canvas border-line text-ink-secondary hover:text-ink'
                }`}
              >
                {cat}
              </button>
            ))}
          </div>

          <div className="divide-y divide-line">
            {filteredTopics.map((item, idx) => (
              <section key={idx} className="py-10 first:pt-2 space-y-6">
                <div className="space-y-1.5">
                  <span className="text-xs font-mono text-accent uppercase tracking-wider">
                    {item.category}
                  </span>
                  <h2 className="font-serif text-2xl font-medium text-ink">
                    {item.title}
                  </h2>
                  <p className="text-[15px] text-ink-secondary leading-relaxed">
                    {item.overview}
                  </p>
                </div>

                {item.comparisonTable && (
                  <div className="overflow-x-auto rounded-lg border border-line">
                    <table className="w-full text-left text-sm">
                      <thead className="bg-sidebar text-ink-muted font-mono uppercase text-[11px] tracking-wider border-b border-line">
                        <tr>
                          <th className="px-4 py-3 font-medium">Service / Option</th>
                          <th className="px-4 py-3 font-medium">Latency / Access</th>
                          <th className="px-4 py-3 font-medium">Durability / Min</th>
                          <th className="px-4 py-3 font-medium">Cost / Retrieval</th>
                          <th className="px-4 py-3 font-medium">Best Use Case</th>
                        </tr>
                      </thead>
                      <tbody className="divide-y divide-line">
                        {item.comparisonTable.map((row, rIdx) => (
                          <tr key={rIdx} className="hover:bg-sidebar/70 transition-colors">
                            <td className="px-4 py-3.5 font-medium text-ink whitespace-nowrap">
                              {row.class}
                            </td>
                            <td className="px-4 py-3.5 text-ink-secondary">
                              {row.latency}
                            </td>
                            <td className="px-4 py-3.5 text-ink-secondary">
                              {row.minDays}
                            </td>
                            <td className="px-4 py-3.5 text-ink-secondary">
                              {row.retrievalFee}
                            </td>
                            <td className="px-4 py-3.5 text-ink leading-relaxed">
                              {row.bestFor}
                            </td>
                          </tr>
                        ))}
                      </tbody>
                    </table>
                  </div>
                )}

                {item.keyTakeaways && (
                  <div className="border-l-2 border-accent pl-4 py-1 space-y-2">
                    <h3 className="text-xs font-mono font-medium text-accent flex items-center gap-1.5 uppercase tracking-wider">
                      <Lightbulb className="w-3.5 h-3.5" />
                      <span>Key Architecture Rules</span>
                    </h3>
                    <ul className="space-y-1.5 text-sm text-ink-secondary">
                      {item.keyTakeaways.map((point, pIdx) => (
                        <li key={pIdx} className="flex items-start gap-2">
                          <CheckCircle2 className="w-4 h-4 text-emerald-600 dark:text-emerald-400 shrink-0 mt-0.5" />
                          <span className="leading-relaxed">{point}</span>
                        </li>
                      ))}
                    </ul>
                  </div>
                )}
              </section>
            ))}
          </div>
        </div>
      )}

    </div>
  );
}
