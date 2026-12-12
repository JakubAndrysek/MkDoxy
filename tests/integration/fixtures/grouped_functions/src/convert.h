/** @file */
/** @defgroup conversions Conversions */

/** An input value. */
struct Value {};

/** @ingroup conversions
 * @brief Convert the global pointer.
 * @details Accepts a @ref Value instance.
 */
extern void convert(Value *input);

/** @ingroup conversions
 * @brief Convert the integer overload.
 */
void convert(int input);

namespace sample {
/** @ingroup conversions
 * @brief Convert inside the sample namespace.
 */
void convert(Value *input);
}

/** An ordinary file function. */
void reset();
