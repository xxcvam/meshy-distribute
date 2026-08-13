import type { XiaohongshuContent } from "../../data/types";
import { RobotAvatar } from "../RobotMark";
import { IconHeart, IconStar, IconComment } from "../icons";
import { CoverImage, AltText } from "./parts";

// 小红书预览卡。互动图标不显示虚构计数。
export function XiaohongshuCard({ rs, coverSrc }: { rs: XiaohongshuContent; coverSrc: string }) {
  return (
    <article className="overflow-hidden rounded-2xl border border-black/10 bg-white text-[#333]">
      <CoverImage src={coverSrc} alt={rs.alt} />
      <div className="p-3.5">
        <h3 className="text-[15px] font-bold leading-snug text-[#1f1f1f]">{rs.title}</h3>
        <p className="mt-2 whitespace-pre-line text-[13.5px] leading-relaxed text-[#3a3a3a]">{rs.body}</p>
        <p className="mt-2 text-[13px] leading-relaxed text-[#3a5c9a]">{rs.hashtags}</p>
        <AltText alt={rs.alt} className="mt-2.5 text-[12px] text-neutral-400" />

        <div className="mt-3 flex items-center gap-2 border-t border-black/5 pt-3">
          <RobotAvatar className="h-7 w-7" />
          <span className="text-[13px] font-medium text-[#333]">Meshy</span>
          <button type="button" className="ml-1 rounded-full bg-[#ff2442] px-3 py-1 text-[12px] font-semibold text-white">
            关注
          </button>
          <div className="ml-auto flex items-center gap-3 text-[12px] text-neutral-500">
            <span className="flex items-center gap-1 text-[#ff2442]">
              <IconHeart className="h-4 w-4" />
            </span>
            <span className="flex items-center gap-1">
              <IconStar className="h-4 w-4" />
            </span>
            <span className="flex items-center gap-1">
              <IconComment className="h-4 w-4" />
            </span>
          </div>
        </div>
      </div>
    </article>
  );
}
