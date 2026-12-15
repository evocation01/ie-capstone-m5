"use client";

import React from 'react';
import Link from 'next/link';
import {
  Activity,
  ArrowRight,
  BarChart3,
  BrainCircuit,
  CheckCircle2,
  Database,
  LineChart,
  Layers,
  Package,
  ShoppingCart,
  Sparkles,
  Target,
  TrendingUp,
  XCircle
} from 'lucide-react';
import SidebarLayout from '@/components/SidebarLayout';

const projectStats = [
  { value: '3,049', label: 'CA_1 SKUs', detail: 'High-volume Walmart items', icon: Package },
  { value: '+26.1%', label: 'LightGBM Savings', detail: 'Cost reduction vs. Naive', icon: TrendingUp },
  { value: '$1,098,864', label: 'DeepAR Total Cost', detail: 'Under default costs (-71.5% vs. Naive)', icon: BarChart3 },
  { value: '28 days', label: 'Forecast Horizon', detail: 'Item-Store level predictions', icon: LineChart },
];

const modelTiers = [
  {
    title: 'Tier 1: Classical',
    subtitle: 'Statistical Methods',
    models: 'ARIMA, Holt-Winters',
    icon: Activity,
    accent: 'slate',
    findings: [
      { good: false, text: 'Cannot capture cross-series relationships (trains 1 model per item).' },
      { good: false, text: 'Failed entirely on intermittent / zero-inflated demand.' },
      { good: true, text: 'Extremely fast to compute and explain.' },
    ],
  },
  {
    title: 'Tier 2: Machine Learning',
    subtitle: 'Gradient Boosting',
    models: 'LightGBM, XGBoost',
    icon: Layers,
    accent: 'blue',
    champion: true,
    findings: [
      { good: true, text: 'Global model learns patterns across all items simultaneously.' },
      { good: true, text: 'Handles tabular categorical data (events, prices) natively.' },
      { good: true, text: 'Current champion: 26.1% cost savings vs. Naive baseline.' },
    ],
  },
  {
    title: 'Tier 3: Deep Learning',
    subtitle: 'Sequence Models',
    models: 'LSTM, DeepAR',
    icon: BrainCircuit,
    accent: 'purple',
    findings: [
      { good: true, text: 'DeepAR modeled zero-inflated intermittent demand effectively.' },
      { good: false, text: 'Standard LSTMs suffered from the "Sparsity Penalty".' },
      { good: false, text: 'Requires higher computational resources (CPU-limited training).' },
    ],
  },
];

const timeline = [
  { phase: 'Phase I', title: 'Baseline & Benchmarking', description: 'ETL pipeline, feature engineering, and classical baselines established. LightGBM emerged as champion.' },
  { phase: 'Phase II', title: 'DeepAR & Inventory Simulation', description: 'DeepAR with Negative Binomial likelihood solved the sparsity penalty. Full (Q, r) inventory simulation validated financial impact.' },
];

export default function WalkthroughPage() {
  return (
    <SidebarLayout>
      <div className="p-6 sm:p-8">
        <div className="max-w-5xl mx-auto space-y-10 sm:space-y-14">

          {/* Hero Section */}
          <header className="animate-fade-in space-y-6">
            <div className="inline-flex items-center px-3 py-1 rounded-full bg-blue-100 text-blue-700 text-xs font-bold uppercase tracking-wider">
              Project Walkthrough
            </div>
            <div>
              <h1 className="text-3xl sm:text-5xl font-extrabold tracking-tight text-slate-900">
                ForecastIT: AI-Powered Inventory Intelligence
              </h1>
              <p className="text-base sm:text-lg text-slate-500 mt-3 max-w-3xl leading-relaxed">
                A capstone project forecasting daily sales at the Item-Store level using the M5 Forecasting Dataset (Walmart hierarchical sales data), then transforming forecasts into financial impact through a simulated (Q, r) inventory system.
              </p>
            </div>
            <div className="flex flex-wrap gap-2">
              <span className="px-3 py-1 bg-emerald-100 text-emerald-700 text-xs font-bold rounded-full flex items-center gap-1">
                <CheckCircle2 className="w-3 h-3" /> Phase II Complete
              </span>
              <span className="px-3 py-1 bg-blue-100 text-blue-700 text-xs font-bold rounded-full flex items-center gap-1">
                <Database className="w-3 h-3" /> M5 Dataset
              </span>
              <span className="px-3 py-1 bg-amber-100 text-amber-700 text-xs font-bold rounded-full flex items-center gap-1">
                <Sparkles className="w-3 h-3" /> DeepAR Integrated
              </span>
            </div>
          </header>

          {/* Project Stats */}
          <section className="animate-fade-in" style={{ animationDelay: '100ms' }}>
            <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4 sm:gap-6">
              {projectStats.map((stat) => {
                const Icon = stat.icon;
                return (
                  <div key={stat.label} className="glass-panel p-5 sm:p-6 rounded-2xl border border-slate-200 transition-all duration-300 hover:-translate-y-1 hover:shadow-lg">
                    <div className="flex items-center justify-between mb-3">
                      <p className="text-2xl sm:text-3xl font-extrabold text-slate-900 tracking-tight">{stat.value}</p>
                      <div className="p-2.5 bg-white/80 rounded-xl shadow-sm border border-slate-100">
                        <Icon className="w-5 h-5 text-blue-600" />
                      </div>
                    </div>
                    <p className="text-sm font-bold text-slate-700">{stat.label}</p>
                    <p className="text-xs text-slate-400 mt-1">{stat.detail}</p>
                  </div>
                );
              })}
            </div>
          </section>

          {/* Business Problem */}
          <section className="animate-fade-in" style={{ animationDelay: '200ms' }}>
            <div className="glass-panel p-6 sm:p-10 rounded-3xl">
              <div className="flex items-start gap-4 mb-6">
                <div className="bg-amber-100 p-3 rounded-xl shrink-0">
                  <Target className="w-6 h-6 text-amber-600" />
                </div>
                <div>
                  <h2 className="text-xl sm:text-2xl font-bold text-slate-900">The Business Problem</h2>
                  <p className="text-sm text-slate-500">Why forecast accuracy alone is not enough</p>
                </div>
              </div>
              <div className="space-y-4 text-sm sm:text-base text-slate-600 leading-relaxed">
                <p>
                  In large-scale retail, accurately forecasting daily sales at the granular <strong className="text-slate-800">Item-Store level</strong> is notoriously difficult. The data is highly intermittent (sparse): an item might not sell for days, then suddenly sell multiple units.
                </p>
                <p>
                  When forecasts are wrong, businesses pay in two ways:
                </p>
                <div className="grid grid-cols-1 sm:grid-cols-2 gap-3 sm:gap-4">
                  <div className="bg-amber-50 border border-amber-100 rounded-xl p-4">
                    <p className="font-bold text-amber-800 text-sm">Over-forecasting</p>
                    <p className="text-xs sm:text-sm text-amber-700 mt-1">Excess inventory ties up capital and incurs high <strong>Holding Costs</strong>.</p>
                  </div>
                  <div className="bg-red-50 border border-red-100 rounded-xl p-4">
                    <p className="font-bold text-red-800 text-sm">Under-forecasting</p>
                    <p className="text-xs sm:text-sm text-red-700 mt-1">Empty shelves mean lost sales and severe <strong>Stockout Penalties</strong>.</p>
                  </div>
                </div>
                <p>
                  This project evaluates state-of-the-art forecasting models not just on mathematical error (RMSE), but on their <strong className="text-slate-800">bottom-line financial impact</strong> through a simulated 28-day inventory environment with configurable cost parameters (default: holding $1/unit, stockout $10/unit).
                </p>
              </div>
            </div>
          </section>

          {/* Modeling Journey */}
          <section className="animate-fade-in" style={{ animationDelay: '300ms' }}>
            <div className="mb-6">
              <h2 className="text-xl sm:text-2xl font-bold text-slate-900">The Modeling Journey</h2>
              <p className="text-sm text-slate-500 mt-1">
                Ten-plus models evaluated across three architectural tiers on 3,049 high-volume SKUs.
              </p>
            </div>
            <div className="grid grid-cols-1 lg:grid-cols-3 gap-4 sm:gap-6">
              {modelTiers.map((tier) => {
                const Icon = tier.icon;
                return (
                  <div
                    key={tier.title}
                    className={`glass-panel p-6 sm:p-8 rounded-3xl relative overflow-hidden group transition-all duration-300 hover:-translate-y-1 hover:shadow-lg ${
                      tier.champion ? 'ring-2 ring-blue-500/60' : ''
                    }`}
                  >
                    {tier.champion && (
                      <div className="absolute top-0 right-0 bg-blue-500 text-white text-[10px] font-bold px-3 py-1 rounded-bl-lg">
                        CHAMPION
                      </div>
                    )}
                    <div className="flex items-center justify-between mb-4">
                      <Icon className="w-8 h-8 text-slate-600" />
                    </div>
                    <h3 className="text-lg font-bold text-slate-900">{tier.title}</h3>
                    <p className="text-xs font-semibold text-slate-400 uppercase tracking-wider mb-1">{tier.subtitle}</p>
                    <p className="text-sm font-medium text-slate-600 mb-4">{tier.models}</p>
                    <div className="space-y-2">
                      {tier.findings.map((finding) => (
                        <div key={finding.text} className="flex items-start gap-2 text-sm text-slate-600">
                          {finding.good ? (
                            <CheckCircle2 className="w-4 h-4 text-emerald-500 mt-0.5 shrink-0" />
                          ) : (
                            <XCircle className="w-4 h-4 text-red-400 mt-0.5 shrink-0" />
                          )}
                          <span className={finding.good ? '' : 'text-slate-500'}>{finding.text}</span>
                        </div>
                      ))}
                    </div>
                  </div>
                );
              })}
            </div>
          </section>

          {/* Sparsity Penalty & DeepAR */}
          <section className="animate-fade-in" style={{ animationDelay: '400ms' }}>
            <div className="glass-panel p-6 sm:p-10 rounded-3xl bg-gradient-to-br from-purple-50/60 to-blue-50/40 border border-purple-100">
              <div className="flex items-start gap-4 mb-6">
                <div className="bg-purple-100 p-3 rounded-xl shrink-0">
                  <ShoppingCart className="w-6 h-6 text-purple-600" />
                </div>
                <div>
                  <h2 className="text-xl sm:text-2xl font-bold text-slate-900">The &quot;Sparsity Penalty&quot; &amp; DeepAR</h2>
                  <p className="text-sm text-slate-500">Our Phase II discovery</p>
                </div>
              </div>
              <div className="space-y-4 text-sm sm:text-base text-slate-600 leading-relaxed">
                <p>
                  Standard LSTMs optimize for Mean Squared Error (MSE) on intermittent data. The mathematically safest prediction is a constant fractional value (e.g., <strong>0.4 units/day</strong>) that minimizes average penalty — but never predicts zero.
                </p>
                <div className="bg-white/70 border border-purple-100 rounded-xl p-4 sm:p-5">
                  <p className="text-sm font-bold text-slate-800 mb-2">The Financial Consequence</p>
                  <p className="text-sm text-slate-600">
                    In the inventory simulator, a fractional prediction means the system orders stock every day. Over 28 days, stock accumulates for items that rarely sell, resulting in massive holding costs and artificially expensive forecasts.
                  </p>
                </div>
                <p>
                  Our Phase II solution was <strong className="text-purple-700">DeepAR</strong>, an autoregressive probabilistic model using a <strong className="text-purple-700">Negative Binomial likelihood</strong> specifically designed to output zero-heavy, intermittent demand distributions. Under default cost parameters, the retrained DeepAR model yields a total cost of <strong>$1,098,864</strong> (-71.5% vs. the Naive baseline).
                </p>
              </div>
            </div>
          </section>

          {/* Project Timeline */}
          <section className="animate-fade-in" style={{ animationDelay: '500ms' }}>
            <div className="mb-6">
              <h2 className="text-xl sm:text-2xl font-bold text-slate-900">Project Timeline</h2>
              <p className="text-sm text-slate-500 mt-1">Two phases from baseline to breakthrough</p>
            </div>
            <div className="grid grid-cols-1 md:grid-cols-2 gap-4 sm:gap-6">
              {timeline.map((item) => (
                <div key={item.phase} className="glass-panel p-6 rounded-2xl border border-slate-200">
                  <span className="inline-block px-2.5 py-1 bg-slate-900 text-white text-xs font-bold rounded-full mb-3">
                    {item.phase}
                  </span>
                  <h3 className="text-lg font-bold text-slate-900 mb-2">{item.title}</h3>
                  <p className="text-sm text-slate-600 leading-relaxed">{item.description}</p>
                </div>
              ))}
            </div>
          </section>

          {/* Call to Action */}
          <section className="animate-fade-in pb-4" style={{ animationDelay: '600ms' }}>
            <div className="glass-panel p-6 sm:p-8 rounded-3xl bg-slate-900 text-white text-center">
              <h2 className="text-xl sm:text-2xl font-bold mb-2">Explore the Decision Support System</h2>
              <p className="text-slate-300 text-sm mb-6 max-w-2xl mx-auto">
                Interactively adjust service levels, holding costs, and stockout penalties to see how each model performs financially in real time.
              </p>
              <div className="flex flex-col sm:flex-row gap-3 justify-center">
                <Link
                  href="/"
                  className="inline-flex items-center justify-center gap-2 px-5 py-3 bg-white text-slate-900 rounded-xl font-bold text-sm hover:bg-slate-100 transition-colors"
                >
                  Open Dashboard <ArrowRight className="w-4 h-4" />
                </Link>
                <Link
                  href="/comparison"
                  className="inline-flex items-center justify-center gap-2 px-5 py-3 bg-slate-700 text-white rounded-xl font-bold text-sm hover:bg-slate-600 transition-colors"
                >
                  Model Comparison
                </Link>
              </div>
            </div>
          </section>

        </div>
      </div>
    </SidebarLayout>
  );
}
