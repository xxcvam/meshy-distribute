// 四平台原生预览卡所需的数据形状。字段对齐 server 返回的 content JSON
// （= meshy-distribute 规则卡产出的结构），只保留卡片渲染要用的部分。
// 封面不再走文件名：实时模式下用「你拖入素材」的 objectURL，作为 coverSrc 单独传入。
export type PlatformKey = "x" | "instagram" | "youtube" | "xiaohongshu";

export interface XContent {
  handle: string;
  body: string;
  hashtags: string;
  alt: string;
  badge?: string;
  reply_chip?: string;
  counter_chip?: string;
}

export interface InstagramContent {
  handle: string;
  caption: string;
  hashtags: string;
  alt: string;
  chips?: string[];
}

export interface YouTubeContent {
  title: string;
  channel: string;
  desc: string;
  alt: string;
  badge?: string;
  chips?: string[];
}

export interface XiaohongshuContent {
  title: string;
  body: string;
  hashtags: string;
  alt: string;
}

// 一次生成的四平台结果（server /api/generate 的返回）。
export interface ResultSet {
  brief?: string;
  review_notes: string[];
  x: XContent;
  instagram: InstagramContent;
  youtube: YouTubeContent;
  xiaohongshu: XiaohongshuContent;
}
