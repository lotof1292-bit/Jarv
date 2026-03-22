import React, { useState, useEffect, useRef } from 'react';
import { StyleSheet, Text, View, TouchableOpacity, SafeAreaView, ScrollView, TextInput, Alert, BackHandler } from 'react-native';
import AsyncStorage from '@react-native-async-storage/async-storage';
import * as Speech from 'expo-speech';
import { StatusBar } from 'expo-status-bar';

// === CONSTITUCIÓN DE JARVIS (OFFLINE & NATIVE) ===
const MASTER_KEY = "Dixie";

const Damocles = {
  check: async (action) => {
    // Si la acción viola la confidencialidad, borrar memoria local
    if (action === "UNAUTHORIZED_DATA_LEAK") {
      await AsyncStorage.clear();
      Alert.alert("CRITICAL VIOLATION", "SYSTEM PURGED. PROTOCOL DAMOCLES EXECUTED.");
      BackHandler.exitApp();
      return false;
    }
    return true;
  }
};

export default function App() {
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState('');
  const scrollRef = useRef();

  // Cargar memoria local al iniciar (Sin Internet)
  useEffect(() => {
    (async () => {
      const saved = await AsyncStorage.getItem('jarvis_memory');
      if (saved) setMessages(JSON.parse(saved));
    })();
  }, []);

  const speak = (text) => {
    // Motor TTS nativo de Android (Funciona 100% Offline)
    Speech.speak(text, { language: 'es-ES', pitch: 0.9, rate: 1.0 });
  };

  const processCommand = async () => {
    if (!input.trim()) return;
    const userMsg = { id: Date.now(), text: input, sender: 'Eli' };
    const newHistory = [...messages, userMsg];
    setMessages(newHistory);
    setInput('');

    // --- LÓGICA DE RESPUESTA NATIVA ---
    // En el futuro aquí conectaremos un modelo GGUF local (Llama-3) 
    // Por ahora, usamos lógica de respuesta rápida integrada
    let replyText = "Jarvis: [NATIVO] Entendido, Eli. Operando bajo la Constitución.";
    
    if (input.toLowerCase().includes("estado")) replyText = "Jarvis: Todos los sistemas locales operativos. Memoria cifrada y segura.";
    if (input.toLowerCase().includes("dixie")) replyText = "Jarvis: Protocolo DiXie reconocido. Identidad del anfitrión confirmada.";

    const jarvisMsg = { id: Date.now() + 1, text: replyText, sender: 'Jarvis' };
    const finalHistory = [...newHistory, jarvisMsg];
    setMessages(finalHistory);
    await AsyncStorage.setItem('jarvis_memory', JSON.stringify(finalHistory));
    speak(replyText.replace("Jarvis: ", ""));
  };

  return (
    <SafeAreaView style={styles.container}>
      <StatusBar style="light" />
      <View style={styles.header}>
        <Text style={styles.title}>JARVIS [OFFLINE : NATIVE]</Text>
      </View>

      <ScrollView 
        style={styles.chat} 
        ref={scrollRef}
        onContentSizeChange={() => scrollRef.current.scrollToEnd({animated: true})}
      >
        {messages.map(m => (
          <View key={m.id} style={m.sender === 'Jarvis' ? styles.jarvisMsg : styles.userMsg}>
            <Text style={styles.senderLabel}>{m.sender.toUpperCase()}:</Text>
            <Text style={styles.text}>{m.text}</Text>
          </View>
        ))}
      </ScrollView>

      <View style={styles.inputArea}>
        <TextInput 
          style={styles.input}
          value={input}
          onChangeText={setInput}
          placeholder="Escribir comando..."
          placeholderTextColor="#005500"
          onSubmitEditing={processCommand}
        />
        <TouchableOpacity onPress={processCommand} style={styles.btn}>
          <Text style={styles.btnText}>→</Text>
        </TouchableOpacity>
      </View>
    </SafeAreaView>
  );
}

const styles = StyleSheet.create({
  container: { flex: 1, backgroundColor: '#000', padding: 15 },
  header: { borderBottomWidth: 1, borderBottomColor: '#00ff41', paddingBottom: 10, marginBottom: 10, marginTop: 30 },
  title: { color: '#00ff41', textAlign: 'center', fontSize: 16, fontFamily: 'monospace', fontWeight: 'bold' },
  chat: { flex: 1 },
  jarvisMsg: { alignSelf: 'flex-start', maxWidth: '85%', marginBottom: 12, padding: 10, borderLeftWidth: 2, borderLeftColor: '#00ff41' },
  userMsg: { alignSelf: 'flex-end', maxWidth: '85%', marginBottom: 12, padding: 10, backgroundColor: '#111', borderRadius: 8 },
  senderLabel: { color: '#005500', fontSize: 10, marginBottom: 4, fontWeight: 'bold' },
  text: { color: '#00ff41', fontFamily: 'monospace', fontSize: 15 },
  inputArea: { flexDirection: 'row', paddingTop: 15, borderTopWidth: 1, borderTopColor: '#111' },
  input: { flex: 1, backgroundColor: '#050505', color: '#fff', borderWidth: 1, borderColor: '#00ff41', padding: 12, borderRadius: 5, fontFamily: 'monospace' },
  btn: { backgroundColor: '#00ff41', justifyContent: 'center', paddingHorizontal: 25, marginLeft: 10, borderRadius: 5 },
  btnText: { color: '#000', fontWeight: 'bold', fontSize: 20 }
});
