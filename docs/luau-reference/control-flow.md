---
title: Control Flow
---

# Control Flow

## Continue statement

In addition to break in all loops, Luau supports continue statement. Similar to break, continue must be the last statement in the block.

Note that unlike break, continue is not a keyword. This is required to preserve backwards compatibility with existing code; so this is a continue statement:

```luau
--!hidden mode=nocheck
if x < 0 then
    continue
end
```

Whereas this is a function call:

```luau
--!hidden mode=nocheck
if x < 0 then
    continue()
end
```

When used in repeat..until loops, continue can not skip the declaration of a local variable if that local variable is used in the loop condition; code like this is invalid and won't compile:

```luau
repeat
    do continue end
    local a = 5
until a > 0
```

## If-then-else expressions

In addition to supporting standard if statements, Luau adds support for if expressions. Syntactically, if-then-else expressions look very similar to if statements. However instead of conditionally executing blocks of code, if expressions conditionally evaluate expressions and return the value produced as a result. Also, unlike if statements, if expressions do not terminate with the end keyword.

Here is a simple example of an if-then-else expression:

```luau
local a, b = 6, 7
local maxValue = if a > b then a else b
```

if-then-else expressions may occur in any place a regular expression is used. The if-then-else expression must match if then else ; it can also contain an arbitrary number of elseif clauses, like if then elseif then else . Note that in either case, else is mandatory.

Here's an example demonstrating elseif:

```luau
local x = -21
local sign = if x < 0 then -1 elseif x > 0 then 1 else 0
```

Note: In Luau, the if-then-else expression is preferred vs the standard Lua idiom of writing a and b or c (which roughly simulates a ternary operator). However, the Lua idiom may return an unexpected result if b evaluates to false. The if-then-else expression will behave as expected in all situations.

## Global functions

While most library functions are provided as part of a library like table, a few global functions are exposed without extra namespacing.

```luau
function assert<T>(value: T, message: string?): T
```

assert checks if the value is truthy; if it's not (which means it's false or nil), it raises an error. The error message can be customized with an optional parameter. Upon success the function returns the value argument.

```luau
function error(obj: any, level: number?)
```

error raises an error with the specified object. Note that errors don't have to be strings, although they often are by convention; various error handling mechanisms like pcall preserve the error type. When level is specified, the error raised is turned into a string that contains call frame information for the caller at level level, where 1 refers to the function that called error. This can be useful to attribute the errors to callers, for example error("Expected a valid object", 2) highlights the caller of the function that called error instead of the function itself in the callstack.

```luau
function gcinfo(): number
```

gcinfo returns the total heap size in kilobytes, which includes bytecode objects, global tables as well as the script-allocated objects. Note that Luau uses an incremental garbage collector, and as such at any given point in time the heap may contain both reachable and unreachable objects. The number returned by gcinfo reflects the current heap consumption from the operating system perspective and can fluctuate over time as garbage collector frees objects.

```luau
function getfenv(target: (function | number)?): table
```

Returns the environment table for target function; when target is not a function, it must be a number corresponding to the caller stack index, where 1 means the function that calls getfenv, and the environment table is returned for the corresponding function from the call stack. When target is omitted it defaults to 1, so getfenv() returns the environment table for the calling function.

```luau
function getmetatable(obj: any): table?
```

Returns the metatable for the specified object; when object is not a table or a userdata, the returned metatable is shared between all objects of the same type. Note that when metatable is protected (has a metatable key), the value corresponding to that key is returned instead and may not be a table.

```luau
function next<K, V>(t: { [K]: V }, i: K?): (K, V)?
```

Given the table t, returns the next key-value pair after i in the table traversal order, or nothing if i is the last key. When i is nil, returns the first key-value pair instead.

```luau
function newproxy(mt: boolean?): userdata
```

Creates a new untyped userdata object; when mt is true, the new object has an empty metatable that can be modified using getmetatable.

```luau
function print(args: ...any)
```

Prints all arguments to the standard output, using Tab as a separator.

```luau
function rawequal(a: any, b: any): boolean
```

Returns true iff a and b have the same type and point to the same object (for garbage collected types) or are equal (for value types).

```luau
function rawget<K, V>(t: { [K]: V }, k: K): V?
```

Performs a table lookup with index k and returns the resulting value, if present in the table, or nil. This operation bypasses metatables/index.

```luau
function rawlen<K, V>(t: { [K]: V } | string): number
```

Returns the raw length of the table or string. If it is a string, this operation is identical to #str or string.len(str). This operation bypasses metatables/len.

```luau
function rawset<K, V>(t: { [K] : V }, k: K, v: V)
```

Assigns table field k to the value v. This operation bypasses metatables/newindex.

```luau
function select<T>(i: string, args: ...T): number
function select<T>(i: number, args: ...T): ...T
```

When called with '#' as the first argument, returns the number of remaining parameters passed. Otherwise, returns the subset of parameters starting with the specified index. Index can be specified from the start of the arguments (using 1 as the first argument), or from the end (using -1 as the last argument).

```luau
function setfenv(target: function | number, env: table)
```

Changes the environment table for target function to env; when target is not a function, it must be a number corresponding to the caller stack index, where 1 means the function that calls setfenv, and the environment table is returned for the corresponding function from the call stack.

```luau
function setmetatable(t: table, mt: table?)
```

Changes metatable for the given table. Note that unlike getmetatable, this function only works on tables. If the table already has a protected metatable (has a metatable field), this function errors.

```luau
function tonumber(s: string, base: number?): number?
```

Converts the input string to the number in base base (default 10) and returns the resulting number. If the conversion fails (that is, if the input string doesn't represent a valid number in the specified base), returns nil instead.

```luau
function tostring(obj: any): string
```

Converts the input object to string and returns the result. If the object has a metatable with tostring field, that method is called to perform the conversion.

```luau
function type(obj: any): string
```

Returns the type of the object, which is one of "nil", "boolean", "number", "vector", "string", "table", "function", "userdata", "thread", or "buffer".

```luau
function typeof(obj: any): string
```

Returns the type of the object; for userdata objects that have a metatable with the type field and are defined by the host (not newproxy), returns the value for that key. For custom userdata objects, such as ones returned by newproxy, this function returns "userdata" to make sure host-defined types can not be spoofed.

```luau
function ipairs(t: table): <iterator>
```

Returns the triple (generator, state, nil) that can be used to traverse the table using a for loop. The traversal results in key-value pairs for the numeric portion of the table; key starts from 1 and increases by 1 on each iteration. The traversal terminates when reaching the first nil value (so ipairs can't be used to traverse array-like tables with holes).

```luau
function pairs(t: table): <iterator>
```

Returns the triple (generator, state, nil) that can be used to traverse the table using a for loop. The traversal results in key-value pairs for all keys in the table, numeric and otherwise, but doesn't have a defined order.

```luau
function pcall(f: function, args: ...any): (boolean, ...any)
```

Calls function f with parameters args. If the function succeeds, returns true followed by all return values of f. If the function raises an error, returns false followed by the error object. Note that f can yield, which results in the entire coroutine yielding as well.

```luau
function xpcall(f: function, e: function, args: ...any): (boolean, ...any)
```

Calls function f with parameters args. If the function succeeds, returns true followed by all return values of f. If the function raises an error, calls e with the error object as an argument, and returns false followed by the first return value of e. Note that f can yield, which results in the entire coroutine yielding as well. e can neither yield nor error - if it does raise an error, xpcall returns with false followed by a special error message.

```luau
function unpack<V>(a: {V}, f: number?, t: number?): ...V
```

Returns all values of a with indices in \[f..t\] range. f defaults to 1 and t defaults to #a. Note that this is equivalent to table.unpack.

---

Adapted from the [Luau documentation](https://luau.org/syntax) under the MIT License. See [License](index.md#license).
