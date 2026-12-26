# PID Temperature Controller

The `controller()` function calculates the control signal needed to move the
current temperature toward the set point.

## PID settings

```python
Kp = 1.0
Ki = 0.05
Kd = 5.0
I_MAX = 130.0
```

- `Kp` controls the proportional response to the current error.
- `Ki` controls how strongly past errors affect the output.
- `Kd` controls the response to how quickly the error is changing.
- `I_MAX` limits the stored integral to reduce integral windup.

## Saved state

```python
integral = 0.0
last_error = None
```

The controller needs to remember information between calls:

- `integral` stores the accumulated error.
- `last_error` stores the previous error for the derivative calculation.

`reset_controller()` sets both values back to their initial state before a new
independent run.

## Controller calculation

```python
def controller(curr_temp: float, set_point: float) -> float:
    global integral, last_error

    error = set_point - curr_temp

    integral += error
    integral = max(-I_MAX, min(I_MAX, integral))

    if last_error is None:
        derivative = 0.0
    else:
        derivative = error - last_error
    last_error = error

    return Kp * error + Ki * integral + Kd * derivative
```

The `global` line tells Python to update the saved `integral` and `last_error`
variables defined above the function instead of creating new local variables.

### 1. Calculate the error

```python
error = set_point - curr_temp
```

The error is the difference between the desired temperature and the current
temperature.

- A positive error means the plant is too cold.
- A negative error means the plant is too hot.
- An error of zero means the plant is at the set point.

### 2. Update the integral

```python
integral += error
```

The integral adds the current error to all previous errors. This allows the
controller to provide a continuing output that compensates for heat lost to
the environment.

The integral is limited with:

```python
integral = max(-I_MAX, min(I_MAX, integral))
```

This keeps it between `-130` and `130`. Without this limit, a large error could
accumulate for too long and make the controller continue heating after the
temperature approaches the target.

### 3. Calculate the derivative

```python
if last_error is None:
    derivative = 0.0
else:
    derivative = error - last_error
```

The derivative measures how much the error changed since the previous call.
It helps reduce the control output when the temperature is approaching the set
point quickly.

On the first call there is no previous error, so the derivative is set to zero.
The current error is then saved for the next call:

```python
last_error = error
```

### 4. Return the PID output

```python
return Kp * error + Ki * integral + Kd * derivative
```

The final control signal is the sum of three parts:

```text
P = Kp * error
I = Ki * integral
D = Kd * derivative

control signal = P + I + D
```

A positive result requests heating, while a negative result requests cooling.
The main loop calls the controller once per second, so the integral and
derivative calculations assume a one-second time step.
