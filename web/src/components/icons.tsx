// 轻量行内图标集：stroke 用 currentColor，尺寸由 className 控制。
// 仅用于结果卡里复刻各平台原生操作条（点赞/评论/转发/收藏…）。
type P = { className?: string };
const base = "h-[18px] w-[18px]";

export const IconHeart = ({ className }: P) => (
  <svg viewBox="0 0 24 24" fill="none" className={className ?? base} stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round">
    <path d="M20.8 5.6a5 5 0 0 0-7.1 0L12 7.3l-1.7-1.7a5 5 0 1 0-7.1 7.1l1.7 1.7L12 21.4l7.1-7 1.7-1.7a5 5 0 0 0 0-7.1Z" />
  </svg>
);

export const IconComment = ({ className }: P) => (
  <svg viewBox="0 0 24 24" fill="none" className={className ?? base} stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round">
    <path d="M21 11.5a8.4 8.4 0 0 1-8.5 8.5 8.5 8.5 0 0 1-3.8-.9L3 21l1.9-5.7a8.5 8.5 0 0 1-.9-3.8A8.4 8.4 0 0 1 12.5 3 8.4 8.4 0 0 1 21 11.5Z" />
  </svg>
);

export const IconRetweet = ({ className }: P) => (
  <svg viewBox="0 0 24 24" fill="none" className={className ?? base} stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round">
    <path d="M17 2.5 21 6.5l-4 4" /><path d="M3 12.5v-2a4 4 0 0 1 4-4h14" />
    <path d="M7 21.5 3 17.5l4-4" /><path d="M21 11.5v2a4 4 0 0 1-4 4H3" />
  </svg>
);

export const IconBookmark = ({ className }: P) => (
  <svg viewBox="0 0 24 24" fill="none" className={className ?? base} stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round">
    <path d="M6 3.5h12a1 1 0 0 1 1 1V21l-7-4-7 4V4.5a1 1 0 0 1 1-1Z" />
  </svg>
);

export const IconShare = ({ className }: P) => (
  <svg viewBox="0 0 24 24" fill="none" className={className ?? base} stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round">
    <path d="M4 12v7a1 1 0 0 0 1 1h14a1 1 0 0 0 1-1v-7" /><path d="M16 6l-4-4-4 4" /><path d="M12 2v14" />
  </svg>
);

export const IconVerified = ({ className }: P) => (
  <svg viewBox="0 0 24 24" fill="currentColor" className={className ?? "h-[18px] w-[18px]"}>
    <path d="M12 1.5l2.3 1.7 2.8-.3 1 2.7 2.5 1.3-.6 2.8 1.7 2.3-1.7 2.3.6 2.8-2.5 1.3-1 2.7-2.8-.3L12 22.5l-2.3-1.7-2.8.3-1-2.7-2.5-1.3.6-2.8L2.9 12l1.7-2.3-.6-2.8 2.5-1.3 1-2.7 2.8.3L12 1.5Z" />
    <path d="M10.6 14.6 8 12l-1.2 1.2 3.8 3.8 6.6-6.6L16 9.2l-5.4 5.4Z" fill="#fff" />
  </svg>
);

export const IconPlay = ({ className }: P) => (
  <svg viewBox="0 0 24 24" fill="currentColor" className={className ?? "h-7 w-7"}>
    <path d="M8 5.5v13l11-6.5L8 5.5Z" />
  </svg>
);

export const IconStar = ({ className }: P) => (
  <svg viewBox="0 0 24 24" fill="none" className={className ?? base} stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round">
    <path d="M12 3.5l2.6 5.3 5.9.9-4.3 4.1 1 5.8L12 17.9 6.8 19.6l1-5.8L3.5 9.7l5.9-.9L12 3.5Z" />
  </svg>
);

export const IconCopy = ({ className }: P) => (
  <svg viewBox="0 0 24 24" fill="none" className={className ?? "h-4 w-4"} stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round">
    <rect x="9" y="9" width="11" height="11" rx="2" /><path d="M5 15V5a2 2 0 0 1 2-2h10" />
  </svg>
);

export const IconCheck = ({ className }: P) => (
  <svg viewBox="0 0 24 24" fill="none" className={className ?? "h-4 w-4"} stroke="currentColor" strokeWidth="2.2" strokeLinecap="round" strokeLinejoin="round">
    <path d="M20 6 9 17l-5-5" />
  </svg>
);

export const IconImage = ({ className }: P) => (
  <svg viewBox="0 0 24 24" fill="none" className={className ?? "h-6 w-6"} stroke="currentColor" strokeWidth="1.7" strokeLinecap="round" strokeLinejoin="round">
    <rect x="3" y="4" width="18" height="16" rx="2.5" /><circle cx="8.5" cy="9.5" r="1.6" /><path d="m4 17 5-4 4 3 3-2 4 3" />
  </svg>
);
