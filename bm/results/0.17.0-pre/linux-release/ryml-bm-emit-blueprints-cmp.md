## emit benchmark: blueprints

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-blueprints-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-blueprints-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: blueprints

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-blueprints-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-blueprints-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-blueprints: MB/s](./ryml-bm-emit-blueprints-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-blueprints-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-blueprints: CPU time](./ryml-bm-emit-blueprints-cmp-cpu_time_ms.png)](./ryml-bm-emit-blueprints-cmp-cpu_time_ms.png)

```
+----------------------------------------------------------------------------------------------+
|                                  emit benchmark: blueprints                                  |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt         |  673.51 |  65.99x | 6498.84% |          7.79 |       0.02x |     -98.48% |
| ryml.tree         |  676.38 |  66.27x | 6526.94% |          7.76 |       0.02x |     -98.49% |
| fyaml_str_reserve |   57.44 |   5.63x |  462.79% |         91.33 |       0.18x |     -82.23% |
| fyaml_str         |   57.01 |   5.59x |  458.56% |         92.02 |       0.18x |     -82.10% |
| fyaml_ostream     |   51.20 |   5.02x |  401.68% |        102.46 |       0.20x |     -80.07% |
| yamlcpp_          |   10.21 |   1.00x |    0.00% |        514.02 |       1.00x |       0.00% |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
```

