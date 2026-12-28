#ifndef DMAPS_RATTLE_H
#define DMAPS_RATTLE_H

#include <stddef.h>
#include <stdint.h>

#ifdef __cplusplus
extern "C" {
#endif

/*
 * Preconditions:
 * - idx <= is_comment_len and idx <= out_len.
 * - is_comment_ptr and out_ptr are non-NULL when lengths > 0, non-aliasing.
 * Collects the maximal contiguous run of comment lines (value == 1) immediately
 * preceding `idx` into out_ptr[0..count] in ascending line order, terminating at 0
 * without underflow. Returns `count`.
 */
size_t dmaps_rattle_scan_comments_base(
    const uint32_t *is_comment_ptr, size_t is_comment_len,
    size_t idx,
    size_t *out_ptr, size_t out_len);

size_t dmaps_rattle_scan_comments_opt(
    const uint32_t *is_comment_ptr, size_t is_comment_len,
    size_t idx,
    size_t *out_ptr, size_t out_len);

#ifdef __cplusplus
}
#endif

#endif /* DMAPS_RATTLE_H */
