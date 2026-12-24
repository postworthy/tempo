# River desk

Use a fresh river.Monitor() per desk. All calls are sequential. Basin and gauge are arbitrary nonempty strings, jointly identifying an instrument position. Gauge names can repeat across basins. The same position can receive multiple replacement instruments.

- request(basin, gauge) returns a unique opaque token within this desk and selects the position. Requests can overlap and can finish in any order.
- finish(token, version, cm) reports a sample with nonnegative integer version and depth in whole nonnegative centimetres. A failed request uses finish(token, None, None). The first finish consumes the token even on failure. Ignore all further callbacks for it, including contradictory ones. Retry via a fresh request. Only tokens returned by this desk are in scope.
- panel() initially returns None. Each request immediately shows (basin, gauge, "pending", None). Only the latest request can update it, with its own reply even if the readings map already holds a newer version. Show (basin, gauge, "ready", stage) or (basin, gauge, "failed", None). Keep that result until another selection or replacement of that instrument.
- readings() returns a detached dict snapshot keyed by (basin, gauge), values (version, stage). Initially empty. Accept each current instrument's first successful reply, then only strictly higher versions in arrival order, regardless of selection or request order. Equal versions keep the first sample even on disagreement. Failures leave readings intact.
- replace(basin, gauge) advances that position's generation by one from an initial zero. Forget its reading, clear its panel if selected, and ignore any unfinished work for the retired instrument. Versions restart independently. Other positions continue undisturbed.
- Each accepted map update also enqueues a permanent historical event (basin, gauge, generation, version, stage), even when the stage stays the same. Preserve all such events in acceptance order across positions and replacements.
- deliver(send) offers queued events one at a time to send(event), removing each acknowledged with True. Stop on the first False. A later deliver starts with the refused event, ahead of all newer work. Empty delivery makes no calls. Callbacks return booleans without exceptions or reentry. Delivery leaves panel and readings alone.

Use this stage policy for all outputs. Depths below 45 are "clear", from 45 through 79 are "watch", and from 80 up are "close". Return values of operations other than request, readings and panel are unspecified.
