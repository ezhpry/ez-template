<script setup>
import { ref, onMounted } from "vue";
import axios from "axios";
const status = ref("");

onMounted(async () => {
  // Axios
  try {
    const res = await axios.get("http://127.0.0.1:8000/");
    status.value = res.data.status; 
  } catch (error) {
    console.error("请求失败:", error);
  }
});
</script>

<template>
  <h1>前后端通信测试</h1>
  <p>后端状态：{{ status }}</p>
</template>

<style scoped></style>
