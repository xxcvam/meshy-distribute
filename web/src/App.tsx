import { useEffect, useState } from "react";
import { AppHeader } from "./components/AppHeader";
import { DropZone } from "./components/DropZone";
import { PipelineStages } from "./components/PipelineStages";
import { ResultDeck } from "./components/ResultDeck";
import { generate } from "./lib/api";
import type { ResultSet } from "./data/types";

type Phase = "idle" | "ingesting" | "result" | "error";
type Material = { url: string; kind: "image" | "video"; name: string };

const MIN_ANIM_MS = 1900; // 管线动画至少播这么久，再切结果

export default function App() {
  const [phase, setPhase] = useState<Phase>("idle");
  const [material, setMaterial] = useState<Material | null>(null);
  const [context, setContext] = useState("");
  const [result, setResult] = useState<ResultSet | null>(null);
  const [error, setError] = useState("");
  const [runId, setRunId] = useState(0); // 每次生成自增，重启管线动画

  // 素材预览用 objectURL，切换/卸载时回收。
  useEffect(() => {
    if (material) {
      const url = material.url;
      return () => URL.revokeObjectURL(url);
    }
  }, [material]);

  async function ingest(file: File) {
    const kind: "image" | "video" = file.type.startsWith("video") ? "video" : "image";
    setMaterial({ url: URL.createObjectURL(file), kind, name: file.name });
    setError("");
    setResult(null);
    setRunId((n) => n + 1);
    setPhase("ingesting");
    try {
      const [data] = await Promise.all([
        generate(file, context),
        new Promise((r) => setTimeout(r, MIN_ANIM_MS)),
      ]);
      setResult(data);
      setPhase("result");
    } catch (e) {
      setError(e instanceof Error ? e.message : String(e));
      setPhase("error");
    }
  }

  function reset() {
    setPhase("idle");
    setMaterial(null);
    setResult(null);
    setError("");
  }

  return (
    <div className="bg-meshy min-h-screen">
      <AppHeader />

      <main className="mx-auto max-w-6xl px-5 pb-24 pt-8 sm:pt-12">
        {phase === "idle" && (
          <>
            <section className="mx-auto max-w-2xl text-center">
              <h1 className="text-balance text-3xl font-extrabold leading-tight tracking-tight sm:text-[40px]">
                拖一份素材，<span className="text-lime">四平台</span>原生成稿即出
              </h1>
              <p className="mx-auto mt-3 max-w-xl text-[15px] leading-relaxed text-fg-dim">
                拖入图片 / 视频 → 由你配置的视觉模型按公开规则生成 X · Instagram · YouTube · 小红书四平台草稿。
              </p>
            </section>

            <div className="mx-auto mt-8 max-w-2xl space-y-3">
              <input
                value={context}
                onChange={(e) => setContext(e.target.value)}
                placeholder="可选 · 一句话告诉它这是什么（如：世界杯球星手办，主打 1 秒召唤）"
                className="w-full rounded-2xl border border-ink-line bg-ink-card/40 px-4 py-3 text-sm text-fg placeholder:text-fg-mute outline-none transition focus:border-lime/60 focus:bg-ink-card/70"
              />
              <DropZone onDropFile={ingest} />
            </div>
          </>
        )}

        {phase !== "idle" && material && (
          <div className="mx-auto max-w-5xl">
            <MaterialBar material={material} showReset={phase !== "ingesting"} onReset={reset} />

            {phase === "ingesting" && (
              <div className="mt-5">
                <PipelineStages key={runId} onComplete={() => {}} />
              </div>
            )}

            {phase === "error" && (
              <div className="mt-5 rounded-2xl border border-red-500/30 bg-red-500/10 p-5 text-sm text-red-200">
                <div className="font-semibold">生成失败</div>
                <p className="mt-1 whitespace-pre-line text-red-200/80">{error}</p>
                <button
                  type="button"
                  onClick={reset}
                  className="mt-3 rounded-full bg-ink-ui px-3 py-1.5 text-xs font-medium text-fg-dim ring-1 ring-ink-line transition hover:text-fg hover:ring-lime/50"
                >
                  重新拖素材
                </button>
              </div>
            )}

            {phase === "result" && result && (
              <>
                {result.review_notes.length > 0 && (
                  <div className="mb-5 mt-5 rounded-2xl border border-amber-400/30 bg-amber-400/10 px-4 py-3 text-[13px] text-amber-200">
                    <div className="font-semibold">发布前待确认</div>
                    <ul className="mt-1 list-disc space-y-1 pl-5">
                      {result.review_notes.map((note) => <li key={note}>{note}</li>)}
                    </ul>
                  </div>
                )}
                <div className="mt-6">
                  <ResultDeck set={result} coverSrc={material.url} />
                </div>
              </>
            )}
          </div>
        )}
      </main>
    </div>
  );
}

// 摄取的素材预览条：缩略图 + 文件名（+ 结果/失败态的「重新拖素材」）。
function MaterialBar({
  material,
  showReset,
  onReset,
}: {
  material: Material;
  showReset: boolean;
  onReset: () => void;
}) {
  return (
    <div className="flex items-center gap-3.5 rounded-2xl border border-ink-line bg-ink-card/60 p-3">
      <div className="h-14 w-14 shrink-0 overflow-hidden rounded-xl bg-ink-ui ring-1 ring-ink-line">
        {material.kind === "video" ? (
          <video src={material.url} className="h-full w-full object-cover" muted playsInline />
        ) : (
          <img src={material.url} alt="素材预览" className="h-full w-full object-cover" />
        )}
      </div>
      <div className="min-w-0 flex-1">
        <div className="flex items-center gap-2">
          <span className="rounded-full bg-lime/15 px-2 py-0.5 text-[10px] font-bold text-lime">素材</span>
          <span className="truncate text-sm font-semibold text-fg">{material.name}</span>
        </div>
        <div className="mt-0.5 truncate text-[12px] text-fg-mute">
          {material.kind === "video" ? "本地视频 · 取首帧分析" : "本地图片 · 已摄取"}
        </div>
      </div>
      {showReset && (
        <button
          type="button"
          onClick={onReset}
          className="shrink-0 rounded-full bg-ink-ui px-3 py-1.5 text-xs font-medium text-fg-dim ring-1 ring-ink-line transition hover:text-fg hover:ring-lime/50"
        >
          重新拖素材
        </button>
      )}
    </div>
  );
}
