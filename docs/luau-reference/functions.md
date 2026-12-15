---
title: "Functions & Function Types"
---

# Functions & Function Types

## Creating a script

To create your own testing script, create a new file with .luau as the extension:

```luau
--!file test.luau
--!hidden mode=nonstrict
function ispositive(x)
    return x > 0
end

print(ispositive(1))
print(ispositive("2"))

function isfoo(a)
    return a == "foo"
end

print(isfoo("bar"))
print(isfoo(1))
```

You can now run the file using luau test.luau and analyze it using luau-analyze test.luau.

Note that there are no warnings about calling ispositive() with a string, or calling isfoo() with a number. This is because Luau's type checking uses non-strict mode by default, which only reports errors if it's certain a program will error at runtime.

## Function types

Let's start with something simple.

```luau
local function f(x) return x end

local a: number = f(1)     -- ok
local b: string = f("foo") -- ok
local c: string = f(true)  -- not ok
```

In strict mode, the inferred type of this function f is (A) -> A (take a look at generics), whereas in nonstrict we infer (any) -> any. We know this is true because f can take anything and then return that. If we used x with another concrete type, then we would end up inferring that.

Similarly, we can infer the types of the parameters with ease. By passing a parameter into anything that also has a type, we are saying "this and that has the same type."

```luau
local function greetingsHelper(name: string)
    return "Hello, " .. name
end

local function greetings(name)
    return greetingsHelper(name)
end

print(greetings("Alexander"))          -- ok
print(greetings({name = "Alexander"})) -- not ok
```

---

Adapted from the [Luau documentation](https://luau.org/getting-started) under the MIT License. See [License](index.md#license).
