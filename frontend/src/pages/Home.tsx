import React, { useState } from 'react';
import { HiOutlineDocumentDownload, HiPlus } from 'react-icons/hi';
import { UploadZone } from '../components/UploadZone';
import { PredictionSlider } from '../components/PredictionSlider';
import { HealthScoreCard } from '../components/HealthScoreCard';
import { RiskMeter } from '../components/RiskMeter';
import { ConfidenceChart } from '../components/ConfidenceChart';
import { DiseaseList } from '../components/DiseaseList';
import { HistorySidebar } from '../components/HistorySidebar';
import { LoadingOverlay } from '../components/LoadingOverlay';
import { apiService } from '../services/api';
import type { AnalysisResponse } from '../types';

export const Home: React.FC = () => {
  const [analysis, setAnalysis] = useState<AnalysisResponse | null>(null);
  const [loading, setLoading] = useState<boolean>(false);
  const [error, setError] = useState<string | null>(null);
  const [historyRefreshTrigger, setHistoryRefreshTrigger] = useState<number>(0);

  const handleUploadStart = () => { setLoading(true); setError(null); };

  const handleUploadSuccess = (data: AnalysisResponse) => {
    setAnalysis(data);
    setLoading(false);
    setHistoryRefreshTrigger((prev) => prev + 1);
  };

  const handleUploadError = (message: string) => { setError(message); setLoading(false); };

  const handleSelectHistoryItem = async (id: string) => {
    if (!id) { setAnalysis(null); return; }
    setLoading(true);
    setError(null);
    try {
      const data = await apiService.getHistoryDetail(id);
      setAnalysis(data);
    } catch {
      setError('Failed to load past diagnostic report.');
    } finally {
      setLoading(false);
    }
  };

  const handleDownloadReport = () => {
    if (!analysis) return;
    window.open(apiService.getReportDownloadUrl(analysis.id), '_blank');
  };

  const handleReset = () => { setAnalysis(null); setError(null); };

  return (
    <div className="flex flex-col gap-8">
      <LoadingOverlay isVisible={loading} />

      {/* Error banner */}
      {error && (
        <div className="flex items-center justify-between gap-4 rounded-xl border border-rose-200 bg-rose-50 px-5 py-3.5 text-sm text-rose-700">
          <span className="font-medium">{error}</span>
          <button
            onClick={() => setError(null)}
            className="shrink-0 font-bold text-rose-500 hover:text-rose-700 transition-colors"
          >
            Dismiss ×
          </button>
        </div>
      )}

      {/* Page grid */}
      <div className="grid grid-cols-1 gap-8 xl:grid-cols-[360px_minmax(0,1fr)]">

        {/* ── History Sidebar ── */}
        <div className="xl:sticky xl:top-24 xl:h-[calc(100vh-7rem)]">
          <HistorySidebar
            onSelectItem={handleSelectHistoryItem}
            selectedId={analysis?.id}
            refreshTrigger={historyRefreshTrigger}
          />
        </div>

        {/* ── Main content ── */}
        <div className="min-w-0">

          {!analysis ? (
            /* ────── UPLOAD STATE ────── */
            <div className="flex flex-col gap-8">
              {/* Hero */}
              <div className="pt-2">
                <h1 className="max-w-4xl font-outfit text-4xl font-extrabold tracking-tight text-slate-100 md:text-5xl">
                  AI-Powered Dental Diagnostic Assistant
                </h1>
                <p className="mt-4 max-w-3xl text-lg leading-relaxed text-slate-300">
                  DentAI uses YOLOv8 object detection to screen dental radiographs for pathologies
                  such as caries, gingivitis, calculus, and periapical abscesses. Upload a scan to
                  generate a comprehensive clinical report instantly.
                </p>
              </div>

              {/* Upload card */}
              <UploadZone
                onUploadStart={handleUploadStart}
                onUploadSuccess={handleUploadSuccess}
                onUploadError={handleUploadError}
              />

              {/* Feature pills */}
              <div className="grid grid-cols-1 gap-5 md:grid-cols-3">
                {[
                  { num: '01', title: 'Upload Scan', desc: 'Drop a panoramic or bitewing radiograph (JPG or PNG).' },
                  { num: '02', title: 'Neural Segmentation', desc: 'YOLOv8 detects cavities, infections, and gum disease in real time.' },
                  { num: '03', title: 'Clinical Report', desc: 'Download a hospital-style PDF with overlays and recommendations.' },
                ].map(({ num, title, desc }) => (
                  <div key={num} className="rounded-2xl border border-slate-800/70 bg-slate-900/75 p-5 shadow-lg shadow-slate-950/25 backdrop-blur-sm">
                    <div className="mb-4 flex h-10 w-10 items-center justify-center rounded-xl bg-brand-50 font-bold text-brand-600">
                      {num}
                    </div>
                    <h4 className="mb-1 font-outfit text-base font-bold text-slate-100">{title}</h4>
                    <p className="text-sm leading-relaxed text-slate-300">{desc}</p>
                  </div>
                ))}
              </div>
            </div>

          ) : (
            /* ────── RESULTS STATE ────── */
            <div className="flex flex-col gap-8">

              {/* Patient header bar */}
              <div className="flex flex-wrap items-start justify-between gap-4 border-b border-slate-800 pb-5">
                <div>
                  <div className="flex flex-wrap items-center gap-2.5">
                    <h2 className="font-outfit text-3xl font-bold text-slate-100">
                      {analysis.patient_name}
                    </h2>
                    {analysis.is_demo && (
                      <span className="rounded-full bg-amber-500/15 px-2.5 py-0.5 text-[10px] font-bold text-amber-300">
                        Demo Mode
                      </span>
                    )}
                  </div>
                  <p className="mt-1 text-sm text-slate-400">
                    {analysis.created_at} &nbsp;·&nbsp; ID: {analysis.id}
                  </p>
                </div>

                <div className="flex items-center gap-2.5">
                  <button
                    onClick={handleReset}
                    className="flex items-center gap-1.5 rounded-xl border border-slate-700 bg-slate-900 px-4 py-2 text-sm font-semibold text-slate-200 transition-colors hover:bg-slate-800"
                  >
                    <HiPlus className="h-4 w-4" />
                    New Scan
                  </button>
                  <button
                    onClick={handleDownloadReport}
                    className="flex items-center gap-1.5 rounded-xl bg-brand-600 px-4 py-2 text-sm font-semibold text-white shadow-sm shadow-brand-500/20 transition-colors hover:bg-brand-700"
                  >
                    <HiOutlineDocumentDownload className="h-4 w-4" />
                    PDF Report
                  </button>
                </div>
              </div>

              {/* Demo warning */}
              {analysis.is_demo && analysis.demo_warning && (
                <div className="flex items-start gap-3 rounded-xl border border-amber-200 bg-amber-50 px-5 py-4 text-xs text-amber-800">
                  <span className="text-base">⚠️</span>
                  <span>
                    <strong>YOLOv8 Not Loaded:</strong> The backend is in demo mode — predictions are
                    simulated placeholders to demonstrate the dashboard layout.
                  </span>
                </div>
              )}

              {/* Dashboard grid */}
              <div className="grid grid-cols-1 gap-8 xl:grid-cols-[minmax(0,2.1fr)_minmax(340px,1fr)]">

                {/* Left: scan + disease list */}
                <div className="flex min-w-0 flex-col gap-6">
                  <PredictionSlider
                    originalUrl={analysis.original_image_url}
                    annotatedUrl={analysis.annotated_image_url}
                    isDemo={analysis.is_demo}
                  />

                  {/* Gemini AI Summaries Card */}
                  {(analysis.patient_summary || analysis.clinical_summary) && (
                    <div className="rounded-2xl border border-indigo-100/80 bg-gradient-to-br from-indigo-50/50 to-purple-50/30 p-5 shadow-md dark:border-indigo-950/30 dark:from-indigo-950/10 dark:to-purple-950/5">
                      <div className="flex items-center gap-2 mb-4">
                        <span className="flex h-6 w-6 items-center justify-center rounded-md bg-gradient-to-tr from-indigo-650 to-purple-650 text-white text-xs font-bold shadow-md shadow-indigo-500/20">
                          ✦
                        </span>
                        <h3 className="font-outfit text-sm font-bold text-slate-800 dark:text-slate-200">
                          Gemini AI Insights
                        </h3>
                      </div>
                      
                      <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                        {analysis.patient_summary && (
                          <div className="rounded-xl bg-white/70 p-4 border border-indigo-50/40 dark:bg-slate-900/60 dark:border-indigo-950/20 shadow-sm">
                            <h4 className="text-[10px] font-bold text-indigo-600 dark:text-indigo-400 mb-1.5 uppercase tracking-wider">
                              Patient Friendly Summary
                            </h4>
                            <p className="text-slate-600 dark:text-slate-300 text-xs leading-relaxed">
                              {analysis.patient_summary}
                            </p>
                          </div>
                        )}
                        
                        {analysis.clinical_summary && (
                          <div className="rounded-xl bg-white/70 p-4 border border-indigo-50/40 dark:bg-slate-900/60 dark:border-indigo-950/20 shadow-sm">
                            <h4 className="text-[10px] font-bold text-purple-650 dark:text-purple-400 mb-1.5 uppercase tracking-wider">
                              Clinician Chart Note
                            </h4>
                            <p className="text-slate-600 dark:text-slate-350 text-xs leading-relaxed font-mono">
                              {analysis.clinical_summary}
                            </p>
                          </div>
                        )}
                      </div>
                    </div>
                  )}

                  <DiseaseList detections={analysis.detections} />
                </div>

                {/* Right: metric cards */}
                <div className="flex min-w-0 flex-col gap-5">
                  <HealthScoreCard score={analysis.health_score} />
                  <RiskMeter riskLevel={analysis.overall_risk_level} severity={analysis.overall_severity} />
                  <ConfidenceChart detections={analysis.detections} />
                </div>
              </div>
            </div>
          )}
        </div>
      </div>
    </div>
  );
};
