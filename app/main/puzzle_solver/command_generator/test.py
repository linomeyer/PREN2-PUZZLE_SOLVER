from enum import Enum

class Mode(Enum):
    Take = 0
    Place = 1

# x, y, r
currentPosition = (0, 0, 0)

zSteps = 100
xyStepsMultiplier = 25
rotationMultiplier = 10

commandSet = []

# x, y, r
movements = [(6, 8, 0, Mode.Take), (-3, 12, 16, Mode.Place), (-1, -8, 0, Mode.Take)]

for movement in movements:
    commandSet.append("zAxisMov " + str(zSteps))

    if movement[2] == Mode.Take:
        commandSet.append("puzzlesteps " +
                          str(movement[0] * xyStepsMultiplier) + " " +
                          str(movement[1] * xyStepsMultiplier)
                          )
    else:
        commandSet.append("placingsteps " +
                          str(movement[0] * xyStepsMultiplier) + " " +
                          str(movement[1] * xyStepsMultiplier) + " " +
                          str(movement[2] * rotationMultiplier)
                          )

    currentPosition += movement

    commandSet.append("zAxisMov " + str(-zSteps))
