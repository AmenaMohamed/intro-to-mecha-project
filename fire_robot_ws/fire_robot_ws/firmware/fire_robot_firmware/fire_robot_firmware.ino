// Owner: Member 1 (firmware + protocol), Member 2 (wiring / calibration)
//
// Serial protocol (115200 baud):
//   Arduino -> PC : f1,f2,f3,dist\n
//   PC -> Arduino : pwmL,pwmR,pump\n
//
// TODO: pin map (must match the real wiring)
// TODO: read flame sensors + ultrasonic
// TODO: parse pwmL,pwmR,pump and drive L293D motors + pump
// TODO: stop everything if no command arrives for a while

void setup() {
}

void loop() {
}
