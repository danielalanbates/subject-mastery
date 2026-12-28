# Microcontroller Peripheral Interfacing

Microcontroller peripheral interfacing GPIOs timers PWM ADC DAC interrupts DMA buses SPI I2C UART CAN registers drivers. Peripherals students configure clock trees pin muxes alternate functions directions pullups open drain analog modes interrupts priorities. Students must learn microcontroller interfacing registers drivers polling interrupt driven DMA transfers peripheral buses protocols electrical levels. Microcontroller peripheral advanced level is embedded registers buses timers converters interfaces. Pins multiplex functions. Peripherals attach cores buses clocks interrupts coordinate events asynchronously peripherals.

Timer PWM systems students program timers counters input captures output compares PWM duty resolutions dead times complementary outputs motor drives power converters. Students should generate PWM signals measure duties frequencies encoder captures periods interrupts overflows. Advanced digital level is timer peripheral applications motor control measurements. Counters count clocks events. Compares trigger actions outputs interrupts handlers service events.

ADC DAC interfacing students configure channels sampling times references resolutions sequencers triggers DMA buffers conversions scanning continuous modes. Students should calibrate offsets gains input impedances source settling sample hold errors acquisitions. Microcontroller peripheral interfacing advanced level is converter peripheral configurations calibrations. Samples convert voltages codes. References bound accuracies resolutions bits.

Bus peripherals students implement SPI shifts CS lines modes CPOL CPHA, I2C addressing ACK NACK multi master arbitration repeated starts clock stretching, UART baud framing parity. Students should debug oscilloscope waveforms timing setup hold skews signal integrity pullups terminations. Advanced digital systems level is serial peripheral bus interfacing protocols. Shifts SPI bytes clocks chip selects synchronize devices. Addresses I2C acknowledge clock stretches buses arbitration masters.

For practice configure GPIO timers PWM ADC DMA SPI I2C UART interrupts oscilloscope timings debugs. Microcontroller Peripheral Interfacing at advanced level is pin mux clocks registers interrupts buses converters DMA. Students distinguishing polling interrupt DMA strategies design embedded drivers sensors displays actuators communications systems reliably latencies jitter priorities electrical interfacing levels thresholds noise margins.

Students should generate PWM with a timer peripheral and measure duty cycle on an oscilloscope in the laboratory. They set prescaler and auto-reload values for a twenty kilohertz carrier. Duty steps of ten percent increments should appear cleanly on the trace. Students should then capture an external pulse width with input capture mode. Timer interfacing combines register configuration with measurement verification. That pairing is embedded practice in miniature.


Students should conclude by designing a sensor node that samples an ADC channel by DMA into a circular buffer. Timer-triggered conversions should run without CPU intervention each sample. The main loop processes blocks while DMA refills the alternate half. Students should verify no buffer overruns at the sampling rate chosen. Peripheral autonomy like this is the essence of modern microcontroller use. Polling loops belong in early bring-up only.


Students should also configure interrupt priorities and nesting for competing peripherals in a laboratory exercise. A timer overflow that must never be missed outranks a UART byte handler. Students should measure worst-case latency with a GPIO toggle and oscilloscope. Priority inversion under long handlers is a classic embedded failure. Latency budgets should be written before coding begins. Interrupt architecture is real-time architecture.


Students should also calibrate an ADC channel against a precision reference in the laboratory session. They sweep input voltages and fit offset and gain errors. Correction coefficients then live in firmware calibration tables. Students should verify residual error after correction across temperature. Uncalibrated converters waste resolution on systematic errors. Calibration converts datasheet accuracy into system accuracy.
 Calibration tables convert datasheet converter accuracy into usable system accuracy beyond raw converter figures, indeed in seminar exercises there too.

Peripherals differ from bare GPIO by doing work while the processor is busy. A timer generates pulse-width modulation without software bit-banging, an analog-to-digital converter trades resolution against sample rate, and a direct memory access channel moves blocks of data while the core executes other code. Interrupts invert the polling trade-off: polling wastes cycles checking status flags, while interrupts respond promptly but add entry latency and shared-data hazards that interrupt masking must control. Serial buses divide by speed and wiring: UART is simple point-to-point at agreed baud rates, SPI is fast with separate clock and chip lines, and I2C shares two wires among many devices at lower speed.

## Key ideas
- GPIO pin mux alternate functions directions pullups open drain analog modes clocks register configurations.
- Timers counters captures compares PWM duties dead times encoders overflows interrupts motor measurements applications.
- ADC channels sequencers triggers references sampling settling calibrations DMA conversions scans continuous modes acquisitions.
- SPI CPOL CPHA chip selects shifts modes I2C addresses ACK arbitration clock stretching buses protocols.
- UART baud generators framing parity oversampling errors synchronization serial peripherals microcontroller interfaces implement.
