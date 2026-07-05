import React, { useEffect, useState } from 'react';
import { apiService } from '../services/api';
import type { ModelInfoResponse } from '../types';

export const About: React.FC = () => {
  const [modelInfo, setModelInfo] = useState<ModelInfoResponse | null>(null);
  const [loading, setLoading] = useState<boolean>(true);

  useEffect(() => {
    apiService.getModelInfo()
      .then((data) => setModelInfo(data))
      .catch(() => setModelInfo(null))
      .finally(() => setLoading(false));
  }, []);

  return (
    <div className="mx-auto w-full max-w-6xl">
      {/* Page Header */}
      <div className="mb-10">
        <h1 className="font-outfit text-4xl font-extrabold tracking-tight text-slate-100 md:text-5xl">
          System Specifications
        </h1>
        <p className="mt-3 max-w-3xl text-base text-slate-300">
          Live status of the DentAI diagnostic engine and mapped clinical pathologies.
        </p>
      </div>

      {/* Model Integration Status Card */}
      <div className="rounded-2xl border border-slate-800/70 bg-slate-900/80 shadow-lg shadow-slate-950/25 backdrop-blur-sm">
        <div className="border-b border-slate-800/70 px-6 py-5">
          <h2 className="font-outfit text-lg font-bold text-slate-100">
            YOLOv8 Pipeline Status
          </h2>
        </div>

        <div className="p-6">
          {loading ? (
            <div className="flex items-center justify-center py-8">
              <div className="h-6 w-6 animate-spin rounded-full border-2 border-brand-500 border-t-transparent" />
            </div>
          ) : !modelInfo ? (
              <div className="flex items-start gap-3 rounded-xl border border-rose-500/20 bg-rose-500/10 p-4 text-sm text-rose-200">
              <span className="mt-0.5 text-base">⚠️</span>
              <span>Backend API unreachable. Make sure the FastAPI server is running on port 8000.</span>
            </div>
          ) : (
            <div className="flex flex-col gap-6">

              {/* Status Grid */}
                <div className="grid grid-cols-1 gap-4 sm:grid-cols-2">
                {/* Integration Status */}
                <div className="rounded-xl border border-slate-800 bg-slate-950/60 p-5">
                  <p className="mb-2 text-[10px] font-bold uppercase tracking-widest text-slate-500">
                    Integration Status
                  </p>
                  <div className="flex items-center gap-2.5">
                    <span
                      className={`h-3 w-3 rounded-full ${
                        modelInfo.yolo_model_loaded ? 'bg-emerald-500' : 'bg-amber-400'
                      }`}
                    />
                    <span className={`font-bold ${modelInfo.yolo_model_loaded ? 'text-emerald-700' : 'text-amber-700'}`}>
                      {modelInfo.yolo_model_loaded ? 'Active — YOLOv8 Connected' : 'Developer Demo Mode'}
                    </span>
                  </div>
                  <p className="mt-2 text-sm text-slate-400">{modelInfo.status}</p>
                </div>

                {/* Model Path */}
                <div className="rounded-xl border border-slate-800 bg-slate-950/60 p-5">
                  <p className="mb-2 text-[10px] font-bold uppercase tracking-widest text-slate-500">
                    Weights Path
                  </p>
                  <p className="break-all font-mono text-sm text-slate-300">
                    {modelInfo.model_path}
                  </p>
                </div>
              </div>

              {/* Supported Diseases */}
              <div>
                <p className="mb-3 text-[10px] font-bold uppercase tracking-widest text-slate-500">
                  Mapped Clinical Pathologies ({modelInfo.supported_diseases.length})
                </p>
                <div className="flex flex-wrap gap-2">
                  {modelInfo.supported_diseases.map((disease) => (
                    <span
                      key={disease}
                      className="rounded-lg border border-brand-400/20 bg-brand-500/10 px-3 py-1 text-sm font-semibold text-brand-200"
                    >
                      {disease}
                    </span>
                  ))}
                </div>
              </div>

            </div>
          )}
        </div>
      </div>
    </div>
  );
};
