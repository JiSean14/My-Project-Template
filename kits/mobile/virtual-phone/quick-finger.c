/* Runs on the virtual phone: writes each file to the touch screen, 12 ms apart. A shell needs 120 ms for each,
   and Android takes a finger for resting after 40 ms. Prints how long it took, and the longest wait, in ms. */
#include <fcntl.h>
#include <stdio.h>
#include <time.h>
#include <unistd.h>

static double now(void) {
  struct timespec at;
  clock_gettime(CLOCK_MONOTONIC, &at);
  return at.tv_sec * 1000.0 + at.tv_nsec / 1e6;
}

int main(int count, char **names) {
  static char steps[64][4096];
  static ssize_t sizes[64];
  int device = count > 1 ? open(names[1], O_WRONLY) : -1;
  if (device < 0 || count - 2 > 64) return 1;
  for (int i = 2; i < count; i++) {
    int file = open(names[i], O_RDONLY);
    if (file < 0 || (sizes[i - 2] = read(file, steps[i - 2], sizeof steps[0])) <= 0) return 2;
    close(file);
  }
  double began = now(), last = began, longest = 0;
  for (int i = 0; i < count - 2; i++) {
    if (write(device, steps[i], sizes[i]) != sizes[i]) return 3;
    if (now() - last > longest) longest = now() - last;
    last = now();
    if (i < count - 3) usleep(12000);
  }
  printf("%.0f %.0f\n", now() - began, longest);
  return 0;
}
