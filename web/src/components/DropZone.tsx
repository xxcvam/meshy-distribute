import { useRef, useState } from "react";
import { IconImage } from "./icons";

type Props = {
  onDropFile: (file: File) => void;
};

// 大拖拽区：收图片 / 视频（单或多，取第一份）。也支持点击选择。
// 激活态是品牌 5% 荧光绿的去处。
export function DropZone({ onDropFile }: Props) {
  const [drag, setDrag] = useState(false);
  const inputRef = useRef<HTMLInputElement>(null);

  function handleDrop(e: React.DragEvent) {
    e.preventDefault();
    setDrag(false);
    const file = e.dataTransfer.files?.[0];
    if (file) onDropFile(file);
  }

  return (
    <div
      role="button"
      tabIndex={0}
      onClick={() => inputRef.current?.click()}
      onKeyDown={(e) => {
        if (e.key === "Enter" || e.key === " ") inputRef.current?.click();
      }}
      onDragOver={(e) => {
        e.preventDefault();
        setDrag(true);
      }}
      onDragLeave={(e) => {
        e.preventDefault();
        setDrag(false);
      }}
      onDrop={handleDrop}
      className={
        "group relative flex min-h-[230px] cursor-pointer flex-col items-center justify-center rounded-3xl border-2 border-dashed px-6 py-10 text-center transition " +
        (drag
          ? "border-lime bg-lime/[0.06] shadow-glow"
          : "border-ink-line bg-ink-card/40 hover:border-fg-mute hover:bg-ink-card/70")
      }
    >
      <input
        ref={inputRef}
        type="file"
        accept="image/*,video/*"
        multiple
        hidden
        onChange={(e) => {
          const f = e.target.files?.[0];
          if (f) onDropFile(f);
          e.target.value = "";
        }}
      />
      <span
        className={
          "mb-4 flex h-14 w-14 items-center justify-center rounded-2xl ring-1 transition " +
          (drag ? "bg-lime text-ink ring-lime" : "bg-ink-ui text-fg-dim ring-ink-line group-hover:text-fg")
        }
      >
        <IconImage className="h-7 w-7" />
      </span>
      <div className="text-lg font-bold text-fg">
        {drag ? "松手即可摄取" : "拖入图片 / 视频素材"}
      </div>
      <div className="mt-1.5 text-sm text-fg-dim">
        或点击选择 · 支持单张 / 多张 · 自动出四平台原生成稿
      </div>
      <div className="mt-4 flex flex-wrap items-center justify-center gap-1.5 text-[11px] text-fg-mute">
        <span className="rounded-full bg-ink-ui px-2 py-0.5 ring-1 ring-ink-line">JPG</span>
        <span className="rounded-full bg-ink-ui px-2 py-0.5 ring-1 ring-ink-line">PNG</span>
        <span className="rounded-full bg-ink-ui px-2 py-0.5 ring-1 ring-ink-line">WEBP</span>
        <span className="rounded-full bg-ink-ui px-2 py-0.5 ring-1 ring-ink-line">MP4 / MOV</span>
      </div>
    </div>
  );
}
