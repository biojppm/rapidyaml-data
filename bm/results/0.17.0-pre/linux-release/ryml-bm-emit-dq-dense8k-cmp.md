## emit benchmark: dq-dense8k

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-dq-dense8k-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-dq-dense8k-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: dq-dense8k

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-dq-dense8k-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-dq-dense8k-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-dq-dense8k: MB/s](./ryml-bm-emit-dq-dense8k-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-dq-dense8k-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-dq-dense8k: CPU time](./ryml-bm-emit-dq-dense8k-cmp-cpu_time_ms.png)](./ryml-bm-emit-dq-dense8k-cmp-cpu_time_ms.png)

```
+----------------------------------------------------------------------------------------------+
|                                  emit benchmark: dq-dense8k                                  |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt         |  520.39 |   3.14x |  213.87% |          2.52 |       0.32x |     -68.14% |
| ryml.tree         |  524.89 |   3.17x |  216.58% |          2.50 |       0.32x |     -68.41% |
| fyaml_str_reserve |   50.27 |   0.30x |  -69.68% |         26.08 |       3.30x |     229.78% |
| fyaml_str         |   50.34 |   0.30x |  -69.64% |         26.05 |       3.29x |     229.35% |
| fyaml_ostream     |   48.35 |   0.29x |  -70.84% |         27.12 |       3.43x |     242.93% |
| yamlcpp_          |  165.80 |   1.00x |    0.00% |          7.91 |       1.00x |       0.00% |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
```

