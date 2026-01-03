import React, { useState } from 'react';
import { StyleSheet, Text, View, TextInput, Button, ScrollView, ActivityIndicator } from 'react-native';
import { Picker } from '@react-native-picker/picker';
import axios from 'axios';

// NOTE: Replace API_BASE with your machine's LAN IP if needed, e.g. http://192.168.1.42:5000
const API_BASE = 'http://10.176.147.14:5000';

export default function App() {
  const [years, setYears] = useState('3');
  const [risk, setRisk] = useState('MODERATE');
  const [method, setMethod] = useState('FIXEDSIP');
  const [amount, setAmount] = useState('1000');
  const [annualIncrement, setAnnualIncrement] = useState('10');
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);
  const [error, setError] = useState(null);

  const submit = async () => {
    setLoading(true);
    setError(null);
    setResult(null);
    try {
      const payload = {
        years: parseInt(years, 10) || 1,
        risk_profile: risk,
        details: method === 'LUMPSUM' ? { method: method, amount: parseFloat(amount) || 0 } : { method: method, monthly_investment: parseFloat(amount) || 0 }
      };
      const res = await axios.post(`${API_BASE}/plan`, payload, { timeout: 30000 });
      setResult(res.data);
    } catch (e) {
      console.error(e);
      setError(e.message || 'Request failed');
    } finally {
      setLoading(false);
    }
  };

  return (
    <View style={styles.container}>
      <Text style={styles.title}>Investment Advisor (Mobile)</Text>
      <ScrollView style={styles.form}>
        <Text>Investment horizon (years)</Text>
        <TextInput style={styles.input} keyboardType="numeric" value={years} onChangeText={setYears} />

        <Text>Risk profile</Text>
        <Picker selectedValue={risk} onValueChange={(v) => setRisk(v)}>
          <Picker.Item label="Conservative" value="CONSERVATIVE" />
          <Picker.Item label="Moderate" value="MODERATE" />
          <Picker.Item label="Aggressive" value="AGGRESSIVE" />
        </Picker>

        <Text>Method</Text>
        <Picker selectedValue={method} onValueChange={(v) => setMethod(v)}>
          <Picker.Item label="Fixed SIP" value="FIXEDSIP" />
          <Picker.Item label="StepUp SIP" value="STEPUPSIP" />
          <Picker.Item label="LumpSum" value="LUMPSUM" />
        </Picker>

        <Text>{method === 'LUMPSUM' ? 'Amount (₹)' : 'Monthly investment (₹)'}</Text>
        <TextInput style={styles.input} keyboardType="numeric" value={amount} onChangeText={setAmount} />

        {method === 'STEPUPSIP' && (
          <>
            <Text>Annual increment for Step-up SIP (%)</Text>
            <TextInput style={styles.input} keyboardType="numeric" value={annualIncrement} onChangeText={setAnnualIncrement} />
          </>
        )}

        <Button title="Get Plan" onPress={submit} disabled={loading} />

        {loading && <ActivityIndicator style={{ marginTop: 10 }} />}

        {error && <Text style={styles.error}>{error}</Text>}

        {result && (
          <View style={styles.result}>
            <Text style={styles.resultTitle}>Plan Summary</Text>

            <Text style={styles.sectionTitle}>Portfolio</Text>
            {result.allocation_percentages && Object.entries(result.allocation_percentages).map(([k,v]) => (
              <Text key={k}>{k.replace(/_/g,' ').toUpperCase()}: {v}%</Text>
            ))}

            <Text style={styles.sectionTitle}>Projections</Text>
            {result.projections && Object.entries(result.projections).map(([k,p]) => (
              <View key={k} style={styles.projRow}>
                <Text style={{fontWeight:'600'}}>{k.replace(/_/g,' ').toUpperCase()}</Text>
                <Text>Allocated: ₹{Number(p.allocated).toFixed(2)}</Text>
                <Text>Projected: ₹{Number(p.projected).toFixed(2)}</Text>
                <Text>Gain: ₹{Number(p.gain).toFixed(2)}</Text>
              </View>
            ))}

            <Text style={styles.sectionTitle}>Market Snapshot</Text>
            {result.market_data && result.market_data.nse && result.market_data.nse.indices && (
              <View>
                <Text style={{fontWeight:'600'}}>NSE</Text>
                {Object.entries(result.market_data.nse.indices).map(([k,v]) => (
                  <Text key={k}>{k}: ₹{v.price} ({v.change >=0 ? '+' : ''}{v.change})</Text>
                ))}
              </View>
            )}

            <Text style={styles.sectionTitle}>Totals</Text>
            <Text>Total Invested: ₹{Number(result.total_invested).toFixed(2)}</Text>
            <Text>Total Projected: ₹{Number(result.total_projected).toFixed(2)}</Text>
            <Text>Estimated Gain: ₹{Number(result.estimated_gain).toFixed(2)}</Text>
          </View>
        )}
      </ScrollView>
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    paddingTop: 40,
    paddingHorizontal: 16,
    backgroundColor: '#fff'
  },
  title: {
    fontSize: 20,
    fontWeight: '600',
    marginBottom: 8
  },
  form: {
    flex: 1
  },
  input: {
    borderWidth: 1,
    borderColor: '#ccc',
    padding: 8,
    marginBottom: 12,
    borderRadius: 4
  },
  error: {
    color: 'red',
    marginTop: 8
  },
  result: {
    marginTop: 16,
    padding: 8,
    backgroundColor: '#f7f7f7',
    borderRadius: 4
  },
  resultTitle: {
    fontWeight: '700',
    marginBottom: 8
  }
});
