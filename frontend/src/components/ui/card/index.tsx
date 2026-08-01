import { HTMLAttributes } from "react";
import { cn } from "@/lib/utils";

type Props = HTMLAttributes<HTMLDivElement>;

export default function GlassCard({
  className,
  children,
  ...props
}: Props) {
  return (
    <div
      className={cn(
        "rounded-3xl border border-slate-200 bg-white/80 backdrop-blur-lg shadow-lg p-6",
        className
      )}
      {...props}
    >
      {children}
    </div>
  );
}