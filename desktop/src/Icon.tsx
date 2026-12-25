const PATHS = {
  sidebar: 'M3 5.5A1.5 1.5 0 0 1 4.5 4h11A1.5 1.5 0 0 1 17 5.5v9a1.5 1.5 0 0 1-1.5 1.5h-11A1.5 1.5 0 0 1 3 14.5zM8 4v12',
  search: 'M9 14.5a5.5 5.5 0 1 0 0-11 5.5 5.5 0 0 0 0 11ZM13 13l3.5 3.5',
  back: 'M12 4.5 6.5 10l5.5 5.5',
  out: 'M8 5H5v10h10v-3M11 4h5v5M16 4l-7 7',
  check: 'm4.5 10.5 3.5 3.5 7.5-8',
  bookmark: 'M5.5 3.5h9v13L10 13l-4.5 3.5z',
  spark: 'M10 3l1.7 4.6a1.2 1.2 0 0 0 .7.7L17 10l-4.6 1.7a1.2 1.2 0 0 0-.7.7L10 17l-1.7-4.6a1.2 1.2 0 0 0-.7-.7L3 10l4.6-1.7a1.2 1.2 0 0 0 .7-.7z',
  refresh: 'M16 10a6 6 0 1 1-1.8-4.3L16 7.5M16 3.5v4h-4',
  keyboard: 'M2.5 5.5h15v9h-15zM5.5 8.5h0M8.5 8.5h0M11.5 8.5h0M14.5 8.5h0M6.5 11.5h7',
};

export default function Icon({ name }: { name: keyof typeof PATHS }) {
  return <svg className="icon" viewBox="0 0 20 20" aria-hidden="true"><path d={PATHS[name]} /></svg>;
}
