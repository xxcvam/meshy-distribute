import type { XContent } from "../../data/types";
import { RobotAvatar } from "../RobotMark";
import { IconVerified, IconComment, IconRetweet, IconHeart, IconShare } from "../icons";
import { CoverImage, AltText } from "./parts";

// X / Twitter preview card. Engagement icons intentionally have no invented counts.
export function XCard({ x, coverSrc }: { x: XContent; coverSrc: string }) {
  return (
    <article className="rounded-2xl border border-[#2f3336] bg-black p-4 text-[#e7e9ea]">
      <div className="flex gap-3">
        <RobotAvatar className="h-10 w-10 shrink-0" />
        <div className="min-w-0 flex-1">
          <div className="flex items-center gap-1 text-[15px]">
            <span className="font-bold text-white">Meshy AI</span>
            <IconVerified className="h-[17px] w-[17px] text-[#1d9bf0]" />
            <span className="ml-0.5 truncate text-[#71767b]">{x.handle}</span>
          </div>

          <p className="mt-1 whitespace-pre-line text-[15px] leading-snug text-[#e7e9ea]">{x.body}</p>
          {x.hashtags && <p className="mt-1 text-[15px] text-[#1d9bf0]">{x.hashtags}</p>}

          <CoverImage
            src={coverSrc}
            alt={x.alt}
            badge={x.badge || undefined}
            badgeClass="bottom-2 right-2"
            className="mt-3 overflow-hidden rounded-2xl border border-white/10"
          />
          <AltText alt={x.alt} className="mt-1.5 text-[12px] text-[#71767b]" />

          <div className="mt-3 flex max-w-[340px] items-center justify-between text-[13px] text-[#71767b]">
            <span className="flex items-center gap-1.5 transition hover:text-[#1d9bf0]">
              <IconComment className="h-[18px] w-[18px]" />
            </span>
            <span className="flex items-center gap-1.5 transition hover:text-[#00ba7c]">
              <IconRetweet className="h-[18px] w-[18px]" />
            </span>
            <span className="flex items-center gap-1.5 transition hover:text-[#f91880]">
              <IconHeart className="h-[18px] w-[18px]" />
            </span>
            <span className="flex items-center gap-1.5 transition hover:text-[#1d9bf0]">
              <IconShare className="h-[18px] w-[18px]" />
            </span>
          </div>

          {(x.reply_chip || x.counter_chip) && (
            <div className="mt-3 flex flex-wrap gap-2">
              {x.reply_chip && (
                <span className="rounded-full border border-[#2f3336] px-3 py-1 text-[12px] text-[#e7e9ea]">
                  {x.reply_chip}
                </span>
              )}
              {x.counter_chip && (
                <span className="rounded-full border border-[#2f3336] px-3 py-1 text-[12px] text-[#71767b]">
                  {x.counter_chip}
                </span>
              )}
            </div>
          )}
        </div>
      </div>
    </article>
  );
}
