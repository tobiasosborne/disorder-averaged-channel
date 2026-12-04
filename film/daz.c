/* Set flush-to-zero and denormals-are-zero in the SSE control register of the calling thread.
   Wave-function tails beyond the light cone are far below the smallest normal number; without this
   the stencil runs in denormal arithmetic and is one to two orders of magnitude slower. */
#include <xmmintrin.h>
int set_daz_ftz(void) { _mm_setcsr(_mm_getcsr() | 0x8040); return (int)_mm_getcsr(); }
