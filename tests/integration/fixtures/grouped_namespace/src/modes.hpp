#pragma once

/** @file modes.hpp
 *  @brief Adjustment helpers.
 */

/** @defgroup alpha_tools Alpha tools
 *  @brief Tools for the alpha settings.
 */
/** @defgroup beta_tools Beta tools
 *  @brief Tools for the beta settings.
 */

/** @brief First set of tools. */
namespace alpha {
/** @brief Available alpha settings.
 *  @ingroup alpha_tools
 */
enum class Mode { Low, High };

/** @brief Adjusts an alpha value.
 *  @ingroup alpha_tools
 */
inline int adjust(int value) { return value + 1; }

/** @brief Adjusts an alpha fraction.
 *  @ingroup alpha_tools
 */
inline double step(double value) { return value + 1; }

/** @brief Steps an alpha count.
 *  @ingroup alpha_tools
 */
inline int step(int value) { return value + 1; }

/** @brief An ordinary ungrouped function. */
inline int local(int value) { return value; }
}

/** @brief Second set of tools. */
namespace beta {
/** @brief Available beta settings.
 *  @ingroup beta_tools
 */
enum class Mode { Low, High };

/** @brief Adjusts a beta value.
 *  @ingroup beta_tools
 */
inline int adjust(int value) { return value - 1; }
}

/** @brief Reference for adjustments.
 *  @see alpha::Mode
 *  @see alpha::adjust
 *  @see beta::Mode
 *  @see beta::adjust
 */
inline void adjustment_guide() {}
