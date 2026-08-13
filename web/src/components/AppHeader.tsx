import { RobotMark } from "./RobotMark";

// 品牌头：Meshy 字标 + 小机器人 mark + 一句 tagline。深色克制，绿色只点在 mark 与「四平台」。
export function AppHeader() {
  return (
    <header className="sticky top-0 z-30 border-b border-ink-line/70 bg-ink/80 backdrop-blur supports-[backdrop-filter]:bg-ink/60">
      <div className="mx-auto flex max-w-6xl items-center justify-between px-5 py-3.5">
        <div className="flex items-center gap-2.5">
          <span className="flex h-8 w-8 items-center justify-center rounded-xl bg-ink-card ring-1 ring-ink-line">
            <RobotMark className="h-5 w-5" />
          </span>
          <div className="leading-tight">
            <div className="flex items-center gap-1.5 text-[15px] font-extrabold tracking-tight">
              Meshy <span className="font-semibold text-fg-dim">分发</span>
            </div>
            <div className="text-[11px] text-fg-mute">一份素材 · 四平台原生成稿</div>
          </div>
        </div>
        <a
          href="https://www.meshy.ai"
          target="_blank"
          rel="noreferrer"
          className="hidden items-center gap-1.5 rounded-full bg-ink-ui px-3 py-1.5 text-xs font-medium text-fg-dim ring-1 ring-ink-line transition hover:text-fg hover:ring-lime/50 sm:inline-flex"
        >
          <span className="h-1.5 w-1.5 rounded-full bg-lime shadow-glow-sm" />
          Web-first 原型
        </a>
      </div>
    </header>
  );
}
