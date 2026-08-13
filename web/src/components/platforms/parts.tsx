// 封面图 + 角标 + ALT 角标（覆盖在图上）。src 直接传 URL（实时模式 = 拖入素材的 objectURL）。
export function CoverImage({
  src,
  alt,
  badge,
  badgeClass = "bottom-2 right-2",
  className = "",
}: {
  src: string;
  alt: string;
  badge?: string;
  badgeClass?: string;
  className?: string;
}) {
  return (
    <div className={"relative " + className}>
      <img src={src} alt={alt} loading="lazy" className="block h-auto w-full" />
      <span className="absolute bottom-2 left-2 rounded bg-black/65 px-1.5 py-[3px] text-[10px] font-bold leading-none text-white/90">
        ALT
      </span>
      {badge ? (
        <span
          className={
            "absolute rounded bg-black/80 px-1.5 py-[3px] text-[11px] font-semibold leading-none text-white " +
            badgeClass
          }
        >
          {badge}
        </span>
      ) : null}
    </div>
  );
}

// 无障碍 alt 文案行（六件套之一，结果里要看得见工具产出了 alt）。
export function AltText({ alt, className = "" }: { alt: string; className?: string }) {
  return (
    <p className={"flex gap-1.5 " + className}>
      <span className="shrink-0 text-[9px] font-bold uppercase tracking-wide opacity-60">alt</span>
      <span className="opacity-90">{alt}</span>
    </p>
  );
}
