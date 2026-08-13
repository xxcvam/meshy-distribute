import type { InstagramContent } from "../../data/types";
import { RobotMark } from "../RobotMark";
import { IconHeart, IconComment, IconShare, IconBookmark } from "../icons";
import { CoverImage, AltText } from "./parts";

// Instagram 原生卡：白底、渐变头像环、操作条、加粗 handle + caption。
export function InstagramCard({ ig, coverSrc }: { ig: InstagramContent; coverSrc: string }) {
  return (
    <article className="overflow-hidden rounded-xl border border-black/10 bg-white text-[#262626]">
      <header className="flex items-center gap-2.5 px-3 py-2.5">
        <span className="rounded-full bg-gradient-to-tr from-[#feda75] via-[#d62976] to-[#4f5bd5] p-[2px]">
          <span className="flex h-8 w-8 items-center justify-center rounded-full bg-white ring-2 ring-white">
            <span className="flex h-full w-full items-center justify-center rounded-full bg-ink">
              <RobotMark className="h-[60%] w-[60%]" />
            </span>
          </span>
        </span>
        <span className="text-[13px] font-semibold">{ig.handle}</span>
        <span className="ml-auto text-lg leading-none tracking-tight text-[#262626]">···</span>
      </header>

      <CoverImage src={coverSrc} alt={ig.alt} className="border-y border-black/5" />

      <div className="flex items-center gap-4 px-3 pt-3 text-[#262626]">
        <IconHeart className="h-6 w-6" />
        <IconComment className="h-6 w-6" />
        <IconShare className="h-6 w-6" />
        <IconBookmark className="ml-auto h-6 w-6" />
      </div>

      <div className="px-3 pb-3 pt-2.5 text-[14px] leading-snug">
        <p className="whitespace-pre-line">
          <span className="font-semibold">{ig.handle}</span> {ig.caption}
        </p>
        <p className="mt-1.5 text-[#00376b]">{ig.hashtags}</p>
        {ig.chips && ig.chips.length > 0 && (
          <div className="mt-2.5 flex flex-wrap gap-1.5">
            {ig.chips.map((c) => (
              <span key={c} className="rounded-full bg-neutral-100 px-2.5 py-1 text-[12px] font-medium text-neutral-600">
                {c}
              </span>
            ))}
          </div>
        )}
        <AltText alt={ig.alt} className="mt-2.5 text-[12px] text-neutral-500" />
      </div>
    </article>
  );
}
