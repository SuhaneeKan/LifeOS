type Props = {
  text: string;
};

export default function Badge({ text }: Props) {
  return (
    <span className="rounded-full bg-violet-100 px-3 py-1 text-sm font-medium text-violet-700">
      {text}
    </span>
  );
}