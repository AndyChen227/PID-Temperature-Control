from Plant_Box import Plant_Box
import time



# Implement this function.  It takes in the
# current temperature and a set point (the temperature
# that you want the object at) and returns the value
# that the control temperature should be set to.
# You are free to create external variables to preserve
# state if you wish.  Doing so will (probably) be needed.
Kp = 1.0
Ki = 0.05
Kd = 5.0
I_MAX = 250

integral = 0.0
last_error = None


def reset_controller():
    """Reset the saved PID state before starting a new run."""
    global integral, last_error
    integral = 0.0
    last_error = None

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




def main():

    box = Plant_Box()
    set_point = 80  # C

    # Main loop, do not change this
    while True:
        box.set_control_power(controller(box.get_temp(), set_point))
        box.update_temp()
        time.sleep(0.2)




if __name__ == "__main__":
    main()

