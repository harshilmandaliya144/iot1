import RPi.GPIO as IO
IO.setmode(IO.BOARD)
IO.setup(8,IO.IN)
IO.setup(3,IO.OUT)

while 1:
	if(IO.input(8)==True):
		print("detected")
		IO.output(3,True)
	else:
		print("not detected")
		IO.output(3,False)
