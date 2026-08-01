import { ButtonHTMLAttributes } from "react";
import { cn } from "@/lib/utils";

type Props = ButtonHTMLAttributes<HTMLButtonElement>;

export default function PrimaryButton({
  className,
  children,
  ...props
}: Props) {
  return (
    <button
      className={cn(
        "rounded-2xl bg-violet-600 px-5 py-3 text-white font-semibold transition-all duration-200 hover:bg-violet-700 active:scale-95",
        className
      )}
      {...props}
    >
      {children}
    </button>
  );
}