import time
import Librerie.libAB as AB

def main():
	ab43 = AB.AlphaBot()
	ab43.forward()
	time.sleep(2)
	ab43.stop()
	ab43.backward()
	time.sleep(2)
	ab43.stop()
	ab43.right()
	time.sleep(5)
	ab43.stop()
	ab43.left()
	time.sleep(5)
	ab43.stop()
	print("ho finito")

if __name__ == "__main__":
	main()
