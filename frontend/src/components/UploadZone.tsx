import React, { useState, useCallback } from 'react';
import { useDropzone } from 'react-dropzone';
import { HiOutlineUpload, HiUser, HiExclamationCircle } from 'react-icons/hi';
import { apiService } from '../services/api';
import type { AnalysisResponse } from '../types';

interface UploadZoneProps {
  onUploadStart: () => void;
  onUploadSuccess: (data: AnalysisResponse) => void;
  onUploadError: (message: string) => void;
}

export const UploadZone: React.FC<UploadZoneProps> = ({
  onUploadStart,
  onUploadSuccess,
  onUploadError,
}) => {
  const [patientName, setPatientName] = useState<string>('');
  const [uploadProgress, setUploadProgress] = useState<boolean>(false);

  const onDrop = useCallback(
    async (acceptedFiles: File[]) => {
      if (acceptedFiles.length === 0) return;
      const file = acceptedFiles[0];

      // Validate patient name
      const nameToSubmit = patientName.trim() || 'Anonymous Patient';

      setUploadProgress(true);
      onUploadStart();

      try {
        const response = await apiService.analyzeXray(file, nameToSubmit);
        onUploadSuccess(response);
      } catch (err: any) {
        const errMsg = err.response?.data?.detail || 'Failed to analyze X-ray image. Please try again.';
        onUploadError(errMsg);
      } finally {
        setUploadProgress(false);
      }
    },
    [patientName, onUploadStart, onUploadSuccess, onUploadError]
  );

  const { getRootProps, getInputProps, isDragActive, fileRejections } = useDropzone({
    onDrop,
    accept: {
      'image/jpeg': ['.jpg', '.jpeg'],
      'image/png': ['.png'],
    },
    maxFiles: 1,
    disabled: uploadProgress,
  });

  return (
    <div className="mx-auto w-full max-w-4xl rounded-2xl border border-slate-800/70 bg-slate-900/80 p-8 shadow-xl shadow-slate-950/30 backdrop-blur-sm transition-all">
      {/* Patient Name Input */}
      <div className="mb-7">
        <label htmlFor="patient-name" className="mb-2 block text-base font-semibold text-slate-200">
          Patient Name (Optional)
        </label>
        <div className="relative">
          <div className="pointer-events-none absolute inset-y-0 left-0 flex items-center pl-3 text-slate-400">
            <HiUser className="h-5 w-5" />
          </div>
          <input
            type="text"
            id="patient-name"
            placeholder="e.g. John Doe"
            value={patientName}
            onChange={(e) => setPatientName(e.target.value)}
            disabled={uploadProgress}
            className="block w-full rounded-xl border border-slate-700 bg-slate-950 py-3.5 pl-10 pr-4 text-base text-slate-100 outline-none transition-all placeholder:text-slate-500 focus:border-brand-500 focus:ring-2 focus:ring-brand-500/20"
          />
        </div>
      </div>

      {/* Drag & Drop Area */}
      <div
        {...getRootProps()}
        className={`group relative flex min-h-[280px] flex-col items-center justify-center rounded-xl border-2 border-dashed p-10 text-center transition-all cursor-pointer ${
          isDragActive
            ? 'border-brand-500 bg-brand-500/10'
            : 'border-slate-700 bg-slate-950/50 hover:border-brand-400 hover:bg-slate-950/80'
        } ${uploadProgress ? 'pointer-events-none opacity-50' : ''}`}
      >
        <input {...getInputProps()} />
        
        {/* Upload Icon */}
        <div className="mb-4 flex h-16 w-16 items-center justify-center rounded-xl bg-brand-500/15 text-brand-300 transition-transform group-hover:scale-110">
          <HiOutlineUpload className="h-7 w-7" />
        </div>

        <h3 className="mb-1 font-outfit text-xl font-bold text-slate-100">
          {isDragActive ? 'Drop your X-ray here' : 'Upload dental X-ray'}
        </h3>
        
        <p className="mb-2 max-w-md text-base text-slate-300">
          Drag and drop your dental radiograph here, or click to browse files.
        </p>
        
        <span className="inline-block rounded-md border border-slate-700 bg-slate-900 px-2.5 py-1 text-xs font-semibold text-slate-300">
          Supports PNG, JPG, or JPEG (Max 5MB)
        </span>
      </div>

      {/* Rejections or Error warnings */}
      {fileRejections.length > 0 && (
        <div className="mt-4 flex items-start gap-2.5 rounded-xl border border-rose-500/20 bg-rose-500/10 p-3.5 text-sm text-rose-200">
          <HiExclamationCircle className="h-5 w-5 shrink-0 mt-0.5" />
          <div>
            <span className="font-semibold">Invalid File:</span> Only a single PNG or JPG dental X-ray is allowed. Ensure size is under 5MB.
          </div>
        </div>
      )}
    </div>
  );
};
