<script setup lang="ts">
import { PlusCircleIcon } from "@heroicons/vue/16/solid";
function onGroupButtonContainerClick() {
  // Add your code here
}
</script>

<template>
  <div class="groupButton" @click="onGroupButtonContainerClick">
    <div class="ellipseParent">
      <!-- Layer background shapes -->
      <div class="frameChild" />
      <div class="frameItem" />
      <div class="frameInner" />

      <!-- Main flashcard text -->
      <div class="flashcard">
        <b class="startMemorizingWithContainer flex flex-col justify-center">
          <p class="startMemorizing">Start memorizing</p>
          <p class="startMemorizing">with a set of flashcards</p>
          <p class="startMemorizing">
            <PlusCircleIcon class="w-10 h-10 mt-10" />
          </p>
        </b>
      </div>
    </div>
  </div>
</template>
<style scoped>
.frameChild {
  width: 276.1px;
  position: absolute;
  margin: 0 !important;
  top: calc(50% + 398.74px);
  left: calc(50% + 137.7px);
  filter: blur(22.89px);
  border-radius: 50%;
  background: linear-gradient(
    180deg,
    rgba(255, 234, 72, 0.8),
    rgba(255, 255, 255, 0)
  );
  height: 276.1px;
  transform: rotate(-180deg);
  transform-origin: 0 0;
  z-index: 0;
}
.frameItem {
  width: 391.9px;
  position: absolute;
  margin: 0 !important;
  top: calc(50% + 192.04px);
  left: calc(50% + 195.63px);
  filter: blur(11.44px);
  border-radius: 50%;
  background: linear-gradient(
    180deg,
    rgba(255, 234, 72, 0.8),
    rgba(255, 255, 255, 0)
  );
  height: 391.9px;
  transform: rotate(-180deg);
  transform-origin: 0 0;
  z-index: 1;
}
.frameInner {
  width: 251.8px;
  position: absolute;
  margin: 0 !important;
  top: calc(50% - 92.62px);
  left: calc(50% + 125.54px);
  filter: blur(2.86px);
  border-radius: 50%;
  background: linear-gradient(
    180deg,
    rgba(255, 234, 72, 0.8),
    rgba(255, 255, 255, 0)
  );
  height: 251.8px;
  transform: rotate(-180deg);
  transform-origin: 0 0;
  z-index: 2;
}
.words {
  width: 274.6px;
  position: relative;
  display: none;
}
.startMemorizing {
  margin: 0;
}
.startMemorizingWithContainer {
  text-align: center;
  align-items: center;
  align-self: stretch;
  position: relative;
  font-size: 22.89px;
}
.flashcard {
  align-self: stretch;
  display: flex;
  flex-direction: column;
  align-items: flex-start;
  justify-content: flex-start;
  gap: 17.2px;
  z-index: 3;
}
.iconL {
  width: 17.2px;
  position: relative;
  height: 17.2px;
}
.text {
  position: relative;
  line-height: 17.17px;
  font-weight: 800;
}
.button {
  width: 251.8px;
  border-radius: 11.44px;
  background-color: #ffeea1;
  height: 40.1px;
  display: flex;
  flex-direction: row;
  align-items: center;
  justify-content: center;
  padding: 11.4px 17.2px;
  box-sizing: border-box;
  gap: 5.7px;
}
.groupButton {
  align-self: stretch;
  display: flex;
  flex-direction: row;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  z-index: 4;
  font-size: 14.3px;
  color: #1e1e1e;
  font-family: Playfair;
}
.ellipseParent {
  width: 100%;
  position: relative;
  border-radius: 11.44px;
  height: 100%;
  background-color: #ffc800;
  min-height: 540px;
  max-height: 640px;
  overflow: hidden;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 40.1px 34.3px 22.9px;
  box-sizing: border-box;
  gap: 17.2px;
  text-align: center;
  font-size: 17.17px;
  color: #000;
  font-family: "IBM Plex Serif";
}
.frameChild,
.frameItem,
.frameInner {
  position: absolute;
  max-height: 100%; /* Đảm bảo không vượt chiều cao cha */
  max-width: 100%;
  /* Có thể cân nhắc dùng đơn vị % thay vì px cho top/left nếu muốn responsive */
}
</style>
