import { useState } from "react";
import { copyText } from "../lib/clipboard";
import { IconCopy, IconCheck } from "./icons";

// 一键复制成稿。复制成功是品牌 5% 荧光绿的高光时刻。
export function CopyButton({ text, label = "复制成稿" }: { text: string; label?: string }) {
  const [done, setDone] = useState(false);

  async function onClick() {
    const ok = await copyText(text);
    if (ok) {
      setDone(true);
      window.setTimeout(() => setDone(false), 1600);
    }
  }

  return (
    <button
      type="button"
      onClick={onClick}
      className={
        "inline-flex items-center gap-1.5 rounded-full px-3 py-1.5 text-xs font-semibold transition " +
        (done
          ? "bg-lime text-ink shadow-glow-sm"
          : "bg-ink-ui text-fg-dim ring-1 ring-ink-line hover:text-fg hover:ring-lime/60")
      }
      aria-live="polite"
    >
      {done ? <IconCheck className="h-3.5 w-3.5" /> : <IconCopy className="h-3.5 w-3.5" />}
      {done ? "已复制" : label}
    </button>
  );
}
