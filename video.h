#include "quantum.h"
#include "frames.h"

#define ANIMATION_FRAME_DURATION 33
#define ANIMATION_FRAMES 6572
#define ANIMATION_SIZE 92

uint32_t animation_timer = 0;
uint32_t animation_sleep = 0;
uint16_t animation_frame = 0;

static long int oled_timeout = 600000; // 10 minutes

static void render_animation(void) {

    void animation (void) {
        if (timer_elapsed32(animation_timer) > ANIMATION_FRAME_DURATION) {
            animation_timer = timer_read32();
            oled_write_raw_P(frames[animation_frame++], ANIMATION_SIZE);
            if (animation_frame >= ANIMATION_FRAMES) {
                animation_frame = 0;
            }
        }
    }

    if (get_current_wpm() != 000) {
        oled_on();
        animation();
        animation_sleep = timer_read32();
    } else {
        if (timer_elapsed32(animation_sleep) > oled_timeout) {
            oled_off();
        } else {
            animation();
        }
    }
}