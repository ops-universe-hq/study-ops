/** The first match wins, so names that contain another one come first: JavaScript before Java, C++ before C. */
const LANGUAGES: [RegExp, string][] = [
  [/python|pypy/, 'py'], [/typescript/, 'ts'], [/javascript|node\.?js/, 'js'], [/java/, 'java'], [/kotlin/, 'kt'],
  [/c\+\+|^cpp/, 'cpp'], [/c#|csharp/, 'cs'], [/f#|fsharp/, 'fs'], [/objective-?c/, 'm'], [/octave/, 'm'], [/^go/, 'go'], [/rust/, 'rs'], [/ruby/, 'rb'],
  [/haskell/, 'hs'], [/ocaml/, 'ml'], [/pascal|delphi/, 'pas'], [/perl/, 'pl'], [/php/, 'php'], [/scala/, 'scala'], [/swift/, 'swift'], [/bash/, 'sh'],
  [/erlang/, 'erl'], [/elixir/, 'ex'], [/clojure/, 'clj'], [/lisp/, 'lisp'], [/groovy/, 'groovy'], [/julia/, 'jl'], [/^lua/, 'lua'], [/racket/, 'rkt'],
  [/dart/, 'dart'], [/^ada/, 'adb'], [/cobol/, 'cbl'], [/fortran/, 'f90'], [/visual basic|^vb/, 'vb'], [/^tcl/, 'tcl'], [/^r\b/, 'r'], [/^d\b/, 'd'], [/^(gnu )?c\d*\b/, 'c'],
];

/** The file extension for a language as Codeforces and HackerEarth write it, with its version and compiler: "GNU C++20 (64)", "Python 3". */
export function extensionFor(site: string, language = ''): string {
  const name = language.trim().toLowerCase();
  const found = LANGUAGES.find(([pattern]) => pattern.test(name));
  if (!found) throw new Error(`Unknown ${site} language: ${language || 'none'}`);
  return found[1];
}
