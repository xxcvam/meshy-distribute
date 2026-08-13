import type {
  XContent,
  InstagramContent,
  YouTubeContent,
  XiaohongshuContent,
} from "../data/types";

// 把各平台字段拼成「可直接复制发布」的成稿文本（复制按钮用）。
export const composeX = (x: XContent) => [x.body, x.hashtags].filter(Boolean).join("\n\n");
export const composeInstagram = (i: InstagramContent) =>
  [i.caption, i.hashtags].filter(Boolean).join("\n\n");
export const composeYouTube = (y: YouTubeContent) => `${y.title}\n\n${y.desc}`;
export const composeXiaohongshu = (r: XiaohongshuContent) =>
  [r.title, r.body, r.hashtags].filter(Boolean).join("\n\n");
