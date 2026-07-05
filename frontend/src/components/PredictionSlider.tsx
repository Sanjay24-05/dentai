import React, { useState, useRef, useEffect } from 'react';
import { apiService } from '../services/api';

interface PredictionSliderProps {
  originalUrl: string;
  annotatedUrl: string;
  isDemo?: boolean;
}

export const PredictionSlider: React.FC<PredictionSliderProps> = ({
  originalUrl,
  annotatedUrl,
  isDemo = false,
}) => {
  const [sliderPosition, setSliderPosition] = useState<number>(50); // percentage (0 - 100)
  const [isDragging, setIsDragging] = useState<boolean>(false);
  const containerRef = useRef<HTMLDivElement>(null);

  const handleMove = (clientX: number) => {
    if (!containerRef.current) return;
    const rect = containerRef.current.getBoundingClientRect();
    const x = clientX - rect.left;
    const percentage = Math.max(0, Math.min(100, (x / rect.width) * 100));
    setSliderPosition(percentage);
  };

  const handleMouseMove = (e: React.MouseEvent) => {
    if (!isDragging) return;
    handleMove(e.clientX);
  };

  const handleTouchMove = (e: React.TouchEvent) => {
    if (!isDragging) return;
    if (e.touches.length > 0) {
      handleMove(e.touches[0].clientX);
    }
  };

  // Listen to mouseup outside container to release drag
  useEffect(() => {
    const handleMouseUp = () => setIsDragging(false);
    window.addEventListener('mouseup', handleMouseUp);
    window.addEventListener('touchend', handleMouseUp);
    return () => {
      window.removeEventListener('mouseup', handleMouseUp);
      window.removeEventListener('touchend', handleMouseUp);
    };
  }, []);

  const fullOriginalUrl = apiService.getImageUrl(originalUrl);
  const fullAnnotatedUrl = apiService.getImageUrl(annotatedUrl);

  return (
    <div className="flex flex-col gap-3">
      {/* Slider Container */}
      <div 
        ref={containerRef}
        onMouseDown={() => setIsDragging(true)}
        onTouchStart={() => setIsDragging(true)}
        onMouseMove={handleMouseMove}
        onTouchMove={handleTouchMove}
        className="relative aspect-video w-full overflow-hidden rounded-xl border border-slate-200 bg-black shadow-inner cursor-ew-resize select-none dark:border-slate-800"
      >
        {/* Original Image (Right side / Background) */}
        <img 
          src={fullOriginalUrl} 
          alt="Original X-ray" 
          className="absolute inset-0 h-full w-full object-contain pointer-events-none"
        />

        {/* Labels */}
        <span className="absolute top-3 right-3 z-20 rounded bg-slate-900/80 px-2 py-0.5 text-[10px] font-bold text-white uppercase tracking-wider backdrop-blur-sm">
          Raw Scan
        </span>
        <span className="absolute top-3 left-3 z-20 rounded bg-brand-600/90 px-2 py-0.5 text-[10px] font-bold text-white uppercase tracking-wider backdrop-blur-sm">
          DentAI Pathology Overlays
        </span>

        {/* Annotated Image (Left side / Clipped overlay) */}
        <div 
          className="absolute inset-y-0 left-0 h-full overflow-hidden"
          style={{ width: `${sliderPosition}%` }}
        >
          <div 
            className="h-full"
            style={{ width: containerRef.current ? containerRef.current.getBoundingClientRect().width : '100%' }}
          >
            <img 
              src={fullAnnotatedUrl} 
              alt="Annotated X-ray" 
              className="h-full w-full object-contain pointer-events-none"
              style={{
                width: containerRef.current ? containerRef.current.getBoundingClientRect().width : 'auto',
                maxWidth: 'none'
              }}
            />
          </div>
        </div>

        {/* Vertical Divider / Slider Line */}
        <div 
          className="absolute inset-y-0 z-30 w-1 bg-white cursor-ew-resize"
          style={{ left: `${sliderPosition}%` }}
        >
          {/* Slider Handle Button */}
          <div className="absolute top-1/2 left-1/2 flex h-8 w-8 -translate-x-1/2 -translate-y-1/2 items-center justify-center rounded-full border-2 border-white bg-brand-600 shadow-md text-white transition-transform hover:scale-110 active:scale-95">
            <span className="text-[10px] font-bold">↔</span>
          </div>
        </div>
      </div>
      
      {/* Help message & warning */}
      <div className="flex flex-wrap items-center justify-between gap-2 text-xs text-slate-500 dark:text-slate-400 px-1">
        <span>💡 Drag the center slider to compare the raw dental scan with AI detections.</span>
        
        {isDemo && (
          <span className="rounded bg-amber-500/10 text-amber-500 font-medium px-2 py-0.5 border border-amber-500/20">
            Developer Demo Predictions
          </span>
        )}
      </div>
    </div>
  );
};
