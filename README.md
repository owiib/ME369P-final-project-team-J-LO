link to presentation slides: https://docs.google.com/presentation/d/1qYTnFS2-ldj0Zs8Mv4UHlTEZZt9yIqSnc8YwFUMtFXk/edit?usp=sharing 

Our project involves two coding files, one is the main logic for how the water dispenser works (dispenser.py), 
and the other is the Arduino file (pump_controller.ino) that is to be uploaded to the Arduino so that the systems works.

In order to mimic our project, you will need the same hardware used in our demo (please see the slides for that info)

Assuming you have all of that you are ready to go!
- set the system/circuitry up according to the slides
- download both code files
- upload pump_controller.ino to your Arduino
- open dispenser.py on you favorite IDE
- make sure the PORT in dispenser.py is set to the right port for your Arduino

--- setup complete ---

- run dispenser.py (it will turn on the camera you are using and continue to run until a keyboard interrupt)
- move your water bottle with the corresponding qr code attached into view of the camera
- camera will detect it, then your IDE will give you a countdown to make sure you are ready with the dispenser hose
- then the motor will pour your correct amount based on the qr code
- once the dispenser has stopped pouring it will wait for the qr code to leave its view (so it won't accidentally pour again)
- then you can repeat for as many water bottles as you'd like!

important notes:
- if you have an external camera set up like a webcam then you can change the CAMERA_INDEX to have that camera be selected in the code
- if you change the setup of the motor height, tube curvature, tank height (anything to do with the fluids you may have to recalibrate the FLOWRATE_OZ_PER_S
- you can change the HEADROOM_OZ to give yourself some leeway at the top of the pour so that fluid doesn't pour over, or set the value closer to 0 if you want to be more exact
- you can add any size cup by adding an integer of its fluid ounces into the VALID_SIZES set and then generate a qr code that simply represents a text, that text being the corresponding integer of fluid ounces




