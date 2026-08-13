import type { ReactNode } from "react";
import type { ResultSet } from "../data/types";
import { XCard } from "./platforms/XCard";
import { InstagramCard } from "./platforms/InstagramCard";
import { YouTubeCard } from "./platforms/YouTubeCard";
import { XiaohongshuCard } from "./platforms/XiaohongshuCard";
import { CopyButton } from "./CopyButton";
import { composeX, composeInstagram, composeYouTube, composeXiaohongshu } from "../lib/compose";

// 单平台面板：Meshy 深色工具条（平台名 + 比例 + 复制）+ 下方原生预览卡。
function Panel({
  name,
  ratio,
  accent,
  copyText,
  children,
}: {
  name: string;
  ratio: string;
  accent: string;
  copyText: string;
  children: ReactNode;
}) {
  return (
    <section className="mb-5 break-inside-avoid">
      <div className="mb-2 flex items-center justify-between gap-2">
        <div className="flex items-center gap-2">
          <span className="inline-flex items-center gap-1.5 text-[13px] font-bold text-fg">
            <span className="h-2 w-2 rounded-full" style={{ background: accent }} />
            {name}
          </span>
          <span className="rounded-full bg-ink-ui px-2 py-0.5 text-[10px] font-medium text-fg-mute ring-1 ring-ink-line">
            {ratio}
          </span>
        </div>
        <CopyButton text={copyText} />
      </div>
      {children}
    </section>
  );
}

// 四平台结果牌组：columns 瀑布流，优雅消化 IG/小红书竖卡的高度差。
// coverSrc = 你拖入素材的 objectURL，四平台共用。
export function ResultDeck({ set, coverSrc }: { set: ResultSet; coverSrc: string }) {
  return (
    <div className="columns-1 gap-5 lg:columns-2">
      <Panel name="X" ratio="1:1" accent="#1d9bf0" copyText={composeX(set.x)}>
        <XCard x={set.x} coverSrc={coverSrc} />
      </Panel>
      <Panel name="Instagram" ratio="9:16" accent="#d62976" copyText={composeInstagram(set.instagram)}>
        <InstagramCard ig={set.instagram} coverSrc={coverSrc} />
      </Panel>
      <Panel name="YouTube" ratio="16:9" accent="#ff0000" copyText={composeYouTube(set.youtube)}>
        <YouTubeCard yt={set.youtube} coverSrc={coverSrc} />
      </Panel>
      <Panel name="小红书" ratio="3:4" accent="#ff2442" copyText={composeXiaohongshu(set.xiaohongshu)}>
        <XiaohongshuCard rs={set.xiaohongshu} coverSrc={coverSrc} />
      </Panel>
    </div>
  );
}
