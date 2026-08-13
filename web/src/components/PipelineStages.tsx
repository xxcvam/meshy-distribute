import { useEffect, useRef, useState } from "react";

// 复刻分发管线五阶段语言：摄取→选词→生成→出图→预览。
// 分段填充动画（~2s）卖「在跑管线」的感觉，跑完回调 onComplete。
const STAGES = [
  { key: "ingest", label: "摄取", hint: "读图 / 取帧" },
  { key: "keywords", label: "选词", hint: "辐射关键词三层" },
  { key: "generate", label: "生成", hint: "四平台原生文案" },
  { key: "cover", label: "出图", hint: "分平台封面" },
  { key: "preview", label: "预览", hint: "可发布卡片" },
];

export function PipelineStages({ onComplete }: { onComplete: () => void }) {
  const [idx, setIdx] = useState(0); // 当前进行中的阶段下标
  const doneRef = useRef(onComplete);

  useEffect(() => {
    doneRef.current = onComplete;
  }, [onComplete]);

  useEffect(() => {
    let i = 0;
    const timers: number[] = [];
    const tick = () => {
      i += 1;
      setIdx(i);
      if (i < STAGES.length) timers.push(window.setTimeout(tick, 340));
      else timers.push(window.setTimeout(() => doneRef.current(), 360));
    };
    timers.push(window.setTimeout(tick, 440));
    return () => timers.forEach((t) => clearTimeout(t));
  }, []);

  return (
    <div className="rounded-2xl border border-ink-line bg-ink-card/60 p-5">
      <div className="mb-4 flex items-center gap-2 text-sm font-semibold text-fg">
        <span className="h-2 w-2 animate-pulse-glow rounded-full bg-lime" />
        正在生成四平台成稿…
      </div>
      <div className="flex items-stretch gap-2">
        {STAGES.map((s, i) => {
          const done = idx > i;
          const active = idx === i;
          return (
            <div key={s.key} className="flex-1">
              <div
                className={
                  "h-1.5 w-full overflow-hidden rounded-full " +
                  (done || active ? "bg-ink-ui" : "bg-ink-ui/50")
                }
              >
                <div
                  className={
                    "h-full rounded-full bg-lime transition-all duration-300 " +
                    (done ? "w-full" : active ? "w-2/3 animate-pulse" : "w-0")
                  }
                />
              </div>
              <div className="mt-2">
                <div
                  className={
                    "text-[13px] font-semibold transition-colors " +
                    (done ? "text-lime" : active ? "text-fg" : "text-fg-mute")
                  }
                >
                  {s.label}
                </div>
                <div className="hidden text-[10px] text-fg-mute sm:block">{s.hint}</div>
              </div>
            </div>
          );
        })}
      </div>
    </div>
  );
}
