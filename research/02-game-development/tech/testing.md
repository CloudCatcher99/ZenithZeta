# Automated testing in Unity

- **Edit Mode tests** check plain logic in milliseconds. **Play Mode tests** run over frames with `[UnityTest]`.
- Write each as arrange, act, assert. Use small test scenes.
- The Input System's `InputTestFixture` can press fake buttons.
- Tests run from the command line and write an XML report, so a server can run them for each pull request.

## For ZenithZeta
There are no tests yet. Best first ones, by value:
1. Damage and posture maths, parry window edges.
2. Upgrade stacking in `WeaponModifiers`.
3. `SteerMath.TurnToward` speed cost.
4. Quest data: every ID used exists, no quest is unreachable.
5. Save, load, compare. Then load a broken file.

Our city validators (no clipping, road widths) are already tests in spirit. Run them the same way.

## Source read
- [Automated tests with the Unity Test Framework (Unity)](https://unity.com/how-to/automated-tests-unity-test-framework)
## Lead, not read
- [GameCI, free build and test actions for GitHub](https://game.ci/)
