```mermaid
classDiagram
  class AddExpr {
    symbol : str
  }
  class AndExpr {
    symbol : str
  }
  class ArithmeticExpr {
    computed_value(context: Context) Value | None
    validate() ValueType
  }
  class BinaryExpr {
    symbol : str
    children() tuple[Expr, ...]
    to_string() str
  }
  class BoolLiteral {
    to_string() str
    validate() ValueType
  }
  class CompareExpr {
    OPERATORS
    symbol : str
    computed_value(context: Context) Value | None
    validate() ValueType
  }
  class Context {
    get(name: str) Value
    has(name: str) bool
    record(node: object, outcome: object) None
    set(name: str, value: Value) None
    start_trace() dict[object, object]
  }
  class DivExpr {
    symbol : str
  }
  class DivisionByZeroError {
  }
  class Expr {
    children() tuple['Expr', ...]
    computed_value(context: Context) Value | None
    evaluate(context: Context) Value
    to_string()* str
    validate()* ValueType
  }
  class LoadedData {
    errors : list[str]
    records : list[tuple[str, Context]]
    rules : list[Rule]
  }
  class LogicalExpr {
    validate() ValueType
  }
  class MulExpr {
    symbol : str
  }
  class NotExpr {
    children() tuple[Expr, ...]
    to_string() str
    validate() ValueType
  }
  class NumberLiteral {
    to_string() str
    validate() ValueType
  }
  class OrExpr {
    symbol : str
  }
  class ParseError {
  }
  class Rule {
    action
    expr
    name : str
    evaluate(context: Context) RuleResult
  }
  class RuleEngineError {
  }
  class RuleResult {
    computed : Value | None
    error : str | None
    name : str
    passed : bool
  }
  class SubExpr {
    symbol : str
  }
  class TypeMismatchError {
  }
  class UndefinedVariableError {
    name : str
  }
  class ValueType {
    name
  }
  class VariableExpr {
    to_string() str
    validate() ValueType
  }
  DivisionByZeroError --|> RuleEngineError
  ParseError --|> RuleEngineError
  TypeMismatchError --|> RuleEngineError
  UndefinedVariableError --|> RuleEngineError
  AddExpr --|> ArithmeticExpr
  ArithmeticExpr --|> BinaryExpr
  DivExpr --|> ArithmeticExpr
  MulExpr --|> ArithmeticExpr
  SubExpr --|> ArithmeticExpr
  BinaryExpr --|> Expr
  BoolLiteral --|> Expr
  NumberLiteral --|> Expr
  VariableExpr --|> Expr
  AndExpr --|> LogicalExpr
  CompareExpr --|> BinaryExpr
  LogicalExpr --|> BinaryExpr
  NotExpr --|> Expr
  OrExpr --|> LogicalExpr
  Expr --o Rule : expr

```
