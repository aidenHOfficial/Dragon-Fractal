import turtle
import time
import matplotlib.pyplot as plt
import numpy as np
import cProfile
import pstats

def plot_data(data_dict, x_label, y_label, title, save_name):
  plt.figure()

  for label, data in data_dict.items():
    color = data.get("color", None)
    linestyle = '--' if data.get("dotted", False) else '-'
    plt.plot(data["x"], data["y"], label=label, color=color, linestyle=linestyle)

  plt.xlabel(x_label)
  plt.ylabel(y_label)
  plt.title(title)
  plt.legend()
  plt.savefig(save_name)
  plt.close()

def generate_turn_sequence_recursive(folds):
  if folds < 1:
    raise ValueError("Number of folds must be ≥ 1")
  
  turn_sequence = []

  for i in range(folds):
    inverse_sequence = get_inverse_sequence(turn_sequence)
    turn_sequence.append('1')
    turn_sequence.extend(inverse_sequence)

  return turn_sequence

def get_inverse_sequence(turn_sequence):
  backwards_sequence = turn_sequence[::-1]
  return ['0' if bit == '1' else '1' for bit in backwards_sequence]

def generate_turn_sequence_non_recursive(folds):
  if folds < 1:
    raise ValueError("Number of folds must be ≥ 1")
  
  sequence = []
  sequence_length = (2**folds) - 1

  for i in range(sequence_length):

    j = 0
    n = (i + 1)
    if (n % 2 != 0):
      j = (n - 1) // 2
    else:
      k = n & -n
      j = (-k + n)//(2 * k)

    if (j % 2 == 0):
      sequence.append('1')
    else:
      sequence.append('0')
    
  return sequence

def time_test_function(times_to_loop=10000, function=lambda x: x + 1, problem_size=100):
  startTime = time.time_ns(); 
  while(time.time_ns() - startTime < 1000000000):
    continue
  
  startTime = time.time_ns()

  for i in range(times_to_loop):
    function(problem_size)

  midpointTime = time.time_ns()

  for i in range(times_to_loop):
    continue

  stopTime = time.time_ns()

  averageTime = ((midpointTime - startTime) - (stopTime - midpointTime)) / float(times_to_loop)

  return averageTime

def run_timing_test(times_to_loop, problem_sizes, function):
  runtimes = []
  for i in range(len(problem_sizes)):
    result = time_test_function(times_to_loop, function, problem_sizes[i])
    runtimes.append(result)
    print(f"Completed problem size: {problem_sizes[i]}")
  return runtimes

def draw_fractal():
  screen_width = 600
  screen_height = 400

  screen = turtle.Screen()
  screen.setup(width=screen_width + 40, height=screen_height + 40)

  tom = turtle.Turtle()
  tim = turtle.Turtle()

  tom.shapesize(0.5, 0.5)
  tim.shapesize(0.5, 0.5)

  tom.speed(0)
  tim.speed(0)

  tom.left(90)
  tim.left(90)

  tom.color("red")
  tim.color("blue")

  slow_sequence = []

  def quick_draw(folds, tim):
    n = (2**folds) - 1 
    for i in range(1, n+1):
      tim.forward(3)
      if (get_turn(i) % 2 == 0):
        tim.right(90)
      else: 
        tim.left(90)

  def slow_draw(folds, tom):
    sequence = generate_turn_sequence_recursive(folds)
    for turn in sequence:
      tom.forward(3)
      if turn == "1":
        tom.right(90)
      else:
        tom.left(90)

  quick_draw(11, tim)
  slow_draw(11, tom)

if __name__ == "__main__":
  x = range(1, 12)

  result1 = (run_timing_test(100000, x, generate_turn_sequence_recursive))
  result2 = (run_timing_test(100000, x, generate_turn_sequence_non_recursive))

  coefficients1 = np.polyfit(x, result1, 1)
  slope1 = coefficients1[0]
  intercept1 = coefficients1[1]
  result1_line_of_best_fit = slope1 * x + intercept1

  coefficients2 = np.polyfit(x, result2, 1)
  slope2 = coefficients2[0]
  intercept2 = coefficients2[1]
  result2_line_of_best_fit = slope2 * x + intercept2

  data_dict = {
    "Recursive Generation Results": {"x": x, "y": result1, "color": "blue"},
    "Recursive Generation Line of Best Fit": {"x": x, "y": result1_line_of_best_fit, "color": "blue", "dotted": True},
    
    "Non-Recursive Generation Results": {"x": x, "y": result2, "color": "red"},
    "Non-Recursive Generation Line of Best Fit": {"x": x, "y": result2_line_of_best_fit, "color": "red", "dotted": True},
  }
  plot_data(data_dict, "Folds", "Time", "Turn Sequence Timing Tests", "turn_sequence_timing_tests.png")