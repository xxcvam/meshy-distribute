import type { YouTubeContent } from "../../data/types";
import { RobotAvatar } from "../RobotMark";
import { IconPlay } from "../icons";
import { CoverImage, AltText } from "./parts";

// YouTube 原生卡：缩略图 + 时长角标 + 播放钮，标题加粗、频道行、可滚动描述、标签。
export function YouTubeCard({ yt, coverSrc }: { yt: YouTubeContent; coverSrc: string }) {
  return (
    <article className="overflow-hidden rounded-xl border border-black/10 bg-white text-[#0f0f0f]">
      <div className="relative">
        <CoverImage
          src={coverSrc}
          alt={yt.alt}
          badge={yt.badge || undefined}
          badgeClass="bottom-2 right-2"
        />
        <span className="pointer-events-none absolute inset-0 flex items-center justify-center">
          <span className="flex h-12 w-12 items-center justify-center rounded-full bg-black/55 pl-0.5 text-white">
            <IconPlay className="h-6 w-6" />
          </span>
        </span>
      </div>

      <div className="flex gap-3 p-3">
        <RobotAvatar className="h-9 w-9 shrink-0" />
        <div className="min-w-0 flex-1">
          <h3 className="line-clamp-2 text-[15px] font-semibold leading-snug">{yt.title}</h3>
          <div className="mt-1 text-[12px] text-neutral-500">{yt.channel}</div>
        </div>
      </div>

      <div className="px-3 pb-3">
        <div className="max-h-44 overflow-y-auto whitespace-pre-line rounded-lg bg-neutral-50 p-2.5 text-[12px] leading-relaxed text-neutral-600 scrollbar-thin">
          {yt.desc}
        </div>
        {yt.chips && yt.chips.length > 0 && (
          <div className="mt-2.5 flex flex-wrap gap-1.5">
            {yt.chips.map((c) => (
              <span key={c} className="rounded-md bg-neutral-100 px-2 py-1 text-[11px] font-medium text-neutral-600">
                {c}
              </span>
            ))}
          </div>
        )}
        <AltText alt={yt.alt} className="mt-2.5 text-[12px] text-neutral-500" />
      </div>
    </article>
  );
}
