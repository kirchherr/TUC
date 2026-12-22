/* RFC 0347. Fixed public inputs only. No native build or run is implied. */
#define _GNU_SOURCE
#include "compiler_emitted_c11_workload.h"
#include "generated_compiler_emitted_c11_functions.h"
#include "review.h"

#include <float.h>
#include <limits.h>
#include <linux/capability.h>
#include <linux/seccomp.h>
#include <stdbool.h>
#include <stdio.h>
#include <string.h>
#include <sys/prctl.h>
#include <sys/syscall.h>
#include <unistd.h>

#if !defined(__linux__) || !defined(__ELF__) || !defined(__LP64__) || \
    !defined(__BYTE_ORDER__) || __BYTE_ORDER__ != __ORDER_LITTLE_ENDIAN__ || \
    defined(__FAST_MATH__)
#error "requires Linux ELF64 little endian and strict floating point"
#endif

#if defined(__x86_64__) && !defined(__aarch64__) && defined(TUC_EXPECT_X64)
#define TUC_CPU "x86_64"
#elif defined(__aarch64__) && !defined(__x86_64__) && defined(TUC_EXPECT_ARM64)
#define TUC_CPU "aarch64"
#else
#error "compiler architecture does not match the reviewed plan"
#endif

_Static_assert(CHAR_BIT == 8 && sizeof(float) == 4 && FLT_RADIX == 2 &&
                   FLT_MANT_DIG == 24 && FLT_MIN_EXP == -125 &&
                   FLT_MAX_EXP == 128 && sizeof(void *) == 8,
               "requires binary32 and 64-bit pointers");
_Static_assert(sizeof(TUC_C11_A) == 128 && sizeof(TUC_C11_B) == 64 &&
                   sizeof(expected_projection) == 32 &&
                   sizeof(TUC_C11_EXPECTED_OUTPUT) == 32,
               "unexpected fixed buffer size");

static bool process_guard(void) {
  struct __user_cap_header_struct header = {_LINUX_CAPABILITY_VERSION_3, 0};
  struct __user_cap_data_struct caps[_LINUX_CAPABILITY_U32S_3] = {0};
  if (getuid() != 10001U || geteuid() != 10001U || getgid() != 10001U ||
      getegid() != 10001U ||
      prctl(PR_GET_NO_NEW_PRIVS, 0UL, 0UL, 0UL, 0UL) != 1 ||
      prctl(PR_GET_SECCOMP, 0UL, 0UL, 0UL, 0UL) != SECCOMP_MODE_FILTER ||
      syscall(SYS_capget, &header, caps) != 0) {
    return false;
  }
  for (size_t i = 0; i < _LINUX_CAPABILITY_U32S_3; ++i) {
    if (caps[i].effective || caps[i].permitted || caps[i].inheritable) {
      return false;
    }
  }
  return true;
}

static int report(bool executed, size_t a_bytes, size_t b_bytes) {
  const char *state = executed
      ? "\"mode\":\"execute\",\"calls\":[1,1],\"exact\":[true,true]"
      : "\"mode\":\"preflight\",\"calls\":[0,0],\"exact\":[false,false]";
  const int count = printf(
      "{\"schema\":\"tuc.cpu_isa_worker.v0\",\"cpu\":\"" TUC_CPU
      "\",\"plan\":\"" TUC_PLAN "\",\"process_guard\":true,"
      "\"input_copy_bytes\":[%zu,%zu],%s}\n",
      a_bytes, b_bytes, state);
  return count > 0 && fflush(stdout) == 0 ? 0 : 1;
}

int main(int argc, char **argv) {
  if (argc != 2 || !process_guard()) {
    return 1;
  }
  if (strcmp(argv[1], "--preflight") == 0) {
    return report(false, 0, 0);
  }
  if (strcmp(argv[1], "--execute") != 0) {
    return 1;
  }

  float a[TUC_C11_A_COUNT], b[TUC_C11_B_COUNT];
  float projection[TUC_C11_OUTPUT_COUNT], activated[TUC_C11_OUTPUT_COUNT];
  memcpy(a, TUC_C11_A, sizeof(a));
  memcpy(b, TUC_C11_B, sizeof(b));
  if (memcmp(a, TUC_C11_A, sizeof(a)) || memcmp(b, TUC_C11_B, sizeof(b))) {
    return 1;
  }
  /* A missing store must fail even where the expected ReLU result is zero. */
  memset(projection, 0xff, sizeof(projection));
  memset(activated, 0xff, sizeof(activated));
  tuc_projection_matmul_4x8x2_f32(a, b, projection);
  if (memcmp(projection, expected_projection, sizeof(projection))) {
    return 1;
  }
  tuc_activated_relu_4x2_f32(projection, activated);
  if (memcmp(activated, TUC_C11_EXPECTED_OUTPUT, sizeof(activated))) {
    return 1;
  }
  return report(true, sizeof(a), sizeof(b));
}
