---
title: Luau Reference
---

# Luau Reference

The Luau language reference, as published with the website documentation and the Creator script editor.

## Getting Started

- [An introduction to Luau](intro.md) — Luau is a fast, small, safe, gradually typed embeddable scripting language derived from Lua 5.1.

## Language

- [Luau syntax by example](syntax.md) — An informal reference for Luau's syntax by example.
- [Functions & Function Types](functions.md) — To create your own testing script, create a new file with .luau as the extension:
- [Control Flow](control-flow.md) — An informal reference for Luau's syntax by example.
- [Strings & the string Library](strings.md) — The official reference for Luau's standard library.

## Languages & Libraries

- [Global Functions](globals.md) — The official reference for Luau's standard library.
- [math Library](math.md) — The official reference for Luau's standard library.
- [table Library](table.md) — The official reference for Luau's standard library.
- [coroutine Library](coroutine.md) — The official reference for Luau's standard library.
- [bit32 Library](bit32.md) — The official reference for Luau's standard library.
- [utf8 Library](utf8.md) — The official reference for Luau's standard library.
- [os Library](os.md) — The official reference for Luau's standard library.
- [debug Library](debug.md) — The official reference for Luau's standard library.
- [buffer Library](buffer.md) — The official reference for Luau's standard library.
- [vector Library](vector.md) — The official reference for Luau's standard library.

## Types

- [An introduction to Luau types](types.md) — Luau supports a gradual type system through the use of type annotations and type inference. These types are used to provide warnings, errors, and suggestions for our developers. Type checking helps you find bugs early - while you're writing
- [Primitives and Simple Types](basic-types.md) — The Luau VM supports 10 primitive types:
- [Table Types](table-types.md) — From the type checker perspective, each table can be in one of three states. They are: unsealed table, sealed table, and generic table. This is intended to represent how the table's type is allowed to change.
- [Union and Intersection Types](unions.md) — A union type represents one of the types in this set. If you try to pass a union onto another thing that expects a more specific type, it will fail.
- [Generics and Polymorphism](generics.md) — The type inference engine was built from the ground up to recognize generics. A generic is simply a type parameter in which another type could be slotted in. It's extremely useful because it allows the type inference engine to remember what
- [Type Functions](type-functions.md) — Type functions are functions that run during analysis time and operate on types, instead of runtime values. They can use the types library to transform existing types or create new ones.
- [Type Refinements](refinements.md) — When we check the type of any lvalue (a global, a local, or a property), what we're doing is we're refining the type, hence "type refinement." The support for this is arbitrarily complex, so go at it!
- [Object-Oriented Programming](oop.md) — One common pattern we see with existing Lua/Luau code is the following object-oriented code. While Luau is capable of inferring a decent chunk of this code, it cannot pin down the types of self when it spans multiple methods.
- [Type Checking Considerations](type-checking.md) — Let's say that we have two modules, Foo and Bar. Luau will try to resolve the paths if it can find any require in any scripts. In this case, when you say ./bar, Luau will resolve it as: relative to this script, go to my sibling script named
- [Type Function Library](types-library.md) — The types library is used to create and transform types, and can only be used within type functions.

## Reference

- [Syntax Grammar](grammar.md) — This is the complete syntax grammar for Luau in EBNF. More information about the terminal nodes STRING and NUMBER is available in the syntax section.
- [Attributes](attributes.md) — Luau supports a set of built-in attributes that can be applied to function declarations to adjust the behavior of the compiler, type analysis, or runtime. This page documents all available attributes and their parameters. Attributes are not

## Tooling

- [Luau Lints](lint.md) — Luau comes with a set of linting passes, that help make sure that the code is correct and consistent. Unlike the type checker, that models the behavior of the code thoroughly and points toward type mismatches that are likely to result in ru

## Performance & Sandboxing

- [How we make Luau fast](performance.md) — One of the main goals of Luau is to enable high performance code, with gameplay code being the main use case. This can be viewed as two separate goals:
- [Embedding a sandboxed Luau virtual machine](sandbox.md) — Luau is safe to embed. Broadly speaking, this means that even in the face of untrusted (and in the host platform's case, actively malicious) code, the language and the standard library don't allow unsafe access to the underlying system, and don't have

## Compatibility

- [Lua 5.1 Compatibility](compatibility.md) — Luau is based on Lua 5.1, and as such incorporates all features of 5.1, except for ones that had to be taken out due to sandboxing limitations. Because of backwards compatibility constraints, we don't remove features deprecated by later ver

## License

These pages are an adapted copy of the [Luau documentation](https://luau.org) ([source](https://github.com/luau-lang/site)), used under the MIT License:

```text
MIT License

Copyright (c) 2019-2026 Roblox Corporation
Copyright (c) 1994–2019 Lua.org, PUC-Rio.

Permission is hereby granted, free of charge, to any person obtaining a copy of
this software and associated documentation files (the "Software"), to deal in
the Software without restriction, including without limitation the rights to
use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies
of the Software, and to permit persons to whom the Software is furnished to do
so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```
